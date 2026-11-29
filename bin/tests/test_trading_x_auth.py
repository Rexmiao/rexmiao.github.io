"""Offline tests use only dummy codes/tokens and in-memory fake vaults."""
import base64
import copy
import hashlib
from email.message import Message
import io
import json
from pathlib import Path
import sys
import unittest
from types import SimpleNamespace
from unittest.mock import patch
import urllib.parse
import urllib.error
import urllib.request

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import trading_x_auth as authmod


class MemoryVault:
    def __init__(self, value=None, *, name='', events=None):
        self.value = copy.deepcopy(value)
        self.writes = []
        self.name, self.events = name, events if events is not None else []
        self.fail_write = False
    def read(self):
        return copy.deepcopy(self.value)
    def write(self, value):
        if self.fail_write:
            raise authmod.XClientError('Dummy OS-vault write failed')
        self.events.append(self.name + ':write')
        self.value = copy.deepcopy(value)
        self.writes.append(copy.deepcopy(value))
    def delete(self):
        self.events.append(self.name + ':delete')
        self.value = None


class DummyClient(authmod.XClient):
    def __init__(self, vault, events):
        super().__init__(authmod.ACCOUNT, vault=vault, now=lambda:1000.)
        self.events, self.calls = events, []
        self.identity = dict(username=authmod.ACCOUNT, id='123')
        self.response = dict(access_token='dummy-new-access', refresh_token='dummy-new-refresh',
                             expires_in=7200, token_type='bearer', scope=authmod.MEDIA_SCOPES)
    def _http(self, method, path, **kwargs):
        self.calls.append((method,path,copy.deepcopy(kwargs)))
        self.events.append('token-exchange')
        return copy.deepcopy(self.response)
    def _me(self, token):
        self.events.append('identity-check')
        return copy.deepcopy(self.identity)


class DurableTests(unittest.TestCase):
    def setUp(self):
        self.events, self.clock = [], [1000.]
        old = dict(account=authmod.ACCOUNT, client_id='dummy-public-client-123', user_id='123',
                   access_token='dummy-old-access', refresh_token='dummy-old-refresh', expires_utc=99999.)
        self.primary = MemoryVault(old, name='primary', events=self.events)
        self.pending = MemoryVault(name='pending', events=self.events)
        self.client = DummyClient(self.primary,self.events)
        self.auth = authmod.DurableMediaAuth(client=self.client, pending_vault=self.pending, now=lambda:self.clock[0])
    def prepare(self):
        return self.auth.prepare()
    def callback(self, **changes):
        params = dict(state=self.pending.value['state'],code='dummy-code')
        params.update(changes)
        return self.auth.redirect_uri+'?'+urllib.parse.urlencode(params)
    def test_prepare_reuses_os_pending_across_instances(self):
        first = self.prepare()
        persisted = self.pending.read()
        other = authmod.DurableMediaAuth(client=self.client,pending_vault=self.pending,now=lambda:1100.)
        second = other.prepare()
        self.assertEqual(first['authorization_url'],second['authorization_url'])
        self.assertTrue(second['reused_pending'])
        self.assertEqual(self.pending.value,persisted)
        self.assertEqual(len(self.pending.writes),1)
        self.assertEqual(self.client.calls,[])
    def test_prepare_rebuilds_only_after_expiry(self):
        first = self.prepare()
        self.clock[0] += authmod.PENDING_TTL+1
        second = self.prepare()
        self.assertNotEqual(first['authorization_url'],second['authorization_url'])
        self.assertFalse(second['reused_pending'])
        self.assertEqual(len(self.pending.writes),2)
    def test_url_has_s256_without_verifier_or_tokens(self):
        result = self.prepare()
        params = urllib.parse.parse_qs(urllib.parse.urlsplit(result['authorization_url']).query)
        challenge = base64.urlsafe_b64encode(hashlib.sha256(self.pending.value['verifier'].encode()).digest()).rstrip(b'=').decode()
        self.assertEqual(params['code_challenge'],[challenge])
        self.assertEqual(params['code_challenge_method'],['S256'])
        self.assertEqual(params['redirect_uri'],[authmod.REGISTERED_CALLBACK])
        self.assertEqual(params['scope'],[authmod.MEDIA_SCOPES])
        for secret in (self.pending.value['verifier'],'dummy-old-access','dummy-old-refresh'):
            self.assertNotIn(secret,json.dumps(result))
        self.assertNotIn('code',self.pending.value)
        self.assertNotIn('access_token',self.pending.value)
    def test_wrong_state_and_redirect_are_rejected_before_network(self):
        self.prepare()
        invalid = [self.callback(state='wrong-state'),self.callback().replace(':48731/',':8767/'),
                   self.callback().replace('127.0.0.1','evil.invalid'), self.callback()+'#fragment',
                   self.callback()+'&code=duplicate', ' '+self.callback(), self.callback()+'\n']
        for value in invalid:
            with self.subTest(value=value.split('?')[0]), self.assertRaises(authmod.XClientError):
                self.auth.exchange(value)
        self.assertEqual(self.client.calls,[])
        self.assertEqual(self.primary.writes,[])
    def test_success_stores_actual_media_grant_then_removes_pending(self):
        self.prepare()
        verifier = self.pending.value['verifier']
        self.events.clear()
        result = self.auth.exchange(self.callback())
        self.assertTrue(result['media_write'])
        self.assertEqual(self.events,['token-exchange','identity-check','primary:write','pending:delete'])
        self.assertIsNone(self.pending.value)
        self.assertIn('media.write',self.primary.value['scopes'].split())
        payload = self.client.calls[0][2]['payload']
        self.assertEqual(payload['code_verifier'],verifier)
        self.assertEqual(payload['code'],'dummy-code')
        for secret in (verifier,'dummy-code','dummy-new-access','dummy-new-refresh'):
            self.assertNotIn(secret,json.dumps(result))
    def test_missing_actual_media_scope_does_not_replace_original_credentials(self):
        self.prepare()
        self.client.response['scope'] = 'tweet.read tweet.write users.read offline.access'
        with self.assertRaises(authmod.XClientError):
            self.auth.exchange(self.callback())
        self.assertEqual(self.primary.writes,[])
        self.assertIsNotNone(self.pending.value)
    def test_wrong_account_or_changed_user_id_cannot_be_saved(self):
        self.prepare()
        for identity in [dict(username='someoneelse',id='123'),dict(username=authmod.ACCOUNT,id='456')]:
            self.client.identity = identity
            with self.assertRaises(authmod.XClientError):
                self.auth.exchange(self.callback())
        self.assertEqual(self.primary.writes,[])
        self.assertIsNotNone(self.pending.value)
    def test_failed_primary_vault_write_keeps_pending_for_recovery(self):
        self.prepare()
        self.primary.fail_write = True
        with self.assertRaises(authmod.XClientError):
            self.auth.exchange(self.callback())
        self.assertIsNotNone(self.pending.value)
        self.assertEqual(self.primary.writes,[])
    def test_expired_pending_never_exchanges_code(self):
        self.prepare()
        value = self.callback()
        self.clock[0] += authmod.PENDING_TTL
        with self.assertRaises(authmod.XClientError):
            self.auth.exchange(value)
        self.assertEqual(self.client.calls,[])
    def test_nonexpired_corrupt_pending_is_not_silently_replaced(self):
        self.prepare()
        self.pending.value['client_id']='different-client-123'
        with self.assertRaises(authmod.XClientError):
            self.prepare()
        self.assertEqual(len(self.pending.writes),1)
    def test_cli_hidden_input_authenticates_without_publishing_or_secret_output(self):
        self.prepare()
        value = self.callback()
        verifier = self.pending.value['verifier']
        with patch.object(authmod,'DurableMediaAuth',return_value=self.auth), \
                patch.object(authmod.sys.stdin,'isatty',return_value=True), \
                patch.object(authmod.getpass,'getpass',return_value=value) as hidden, \
                patch('sys.stdout',new_callable=io.StringIO) as output:
            self.assertEqual(authmod.main(['exchange']),0)
        hidden.assert_called_once()
        self.assertEqual([call[1] for call in self.client.calls], ['/oauth2/token'])
        self.assertFalse(hasattr(authmod, 'send_approved'))
        for secret in (value,verifier,'dummy-code','dummy-new-access','dummy-new-refresh'):
            self.assertNotIn(secret,output.getvalue())
    def test_cli_refuses_unhidden_input_before_reading_callback(self):
        self.prepare()
        with patch.object(authmod,'DurableMediaAuth',return_value=self.auth), \
                patch.object(authmod.sys.stdin,'isatty',return_value=False), \
                patch.object(authmod.getpass,'getpass') as hidden, \
                patch('sys.stdout',new_callable=io.StringIO):
            self.assertEqual(authmod.main(['exchange']),1)
        hidden.assert_not_called()
        self.assertEqual(self.client.calls,[])

    def run_listener(self, requests, *, clock=None):
        owner = self
        owner.listener_responses, owner.listener_messages = [], []
        class Server:
            def __init__(self,address,handler):
                self.address,self.handler,self.closed = address,handler,False
                owner.listener_server = self
            def __enter__(self):
                return self
            def __exit__(self,*args):
                self.closed = True
            def handle_request(self):
                path,hosts = requests.pop(0)
                headers = Message()
                for host in hosts:
                    headers.add_header('Host',host)
                fake = SimpleNamespace(path=path,headers=headers,wfile=io.BytesIO(),send_response=unittest.mock.Mock(side_effect=lambda status:owner.events.append('reply:'+str(status))),
                                       send_header=unittest.mock.Mock(),end_headers=unittest.mock.Mock())
                fake.reply = lambda status,message:self.handler.reply(fake,status,message)
                self.handler.do_GET(fake)
                self.handler.log_message(fake,'dummy-code')
                owner.listener_responses.append(fake)
        with patch.object(authmod,'CallbackHTTPServer',side_effect=Server), \
                patch('sys.stderr',new_callable=io.StringIO) as stderr:
            result = authmod.listen(self.auth,now=clock or (lambda:1),emit=owner.listener_messages.append)
        self.assertEqual(stderr.getvalue(),'')
        return result

    def test_listener_exchanges_inside_callback_before_reply_and_closes_without_posting(self):
        prepared = self.prepare()
        callback_path = urllib.parse.urlsplit(self.callback()).path+'?'+urllib.parse.urlsplit(self.callback()).query
        result = self.run_listener([(callback_path,['127.0.0.1:48731'])])
        self.assertTrue(result['media_write'])
        self.assertTrue(self.listener_server.closed)
        self.assertEqual(self.listener_server.address,('127.0.0.1',48731))
        self.assertEqual([call[1] for call in self.client.calls], ['/oauth2/token'])
        self.assertLess(self.events.index('primary:write'), self.events.index('reply:200'))
        self.assertEqual(self.listener_messages[0]['authorization_url'],prepared['authorization_url'])
        self.assertEqual(self.listener_messages[0]['status'],'callback_listener_ready')
        self.assertEqual(self.listener_responses[0].send_response.call_args.args[0],200)
        self.assertNotIn(b'dummy-code',self.listener_responses[0].wfile.getvalue())
        self.assertIsNone(self.pending.value)

    def test_listener_rejects_wrong_duplicate_hosts_and_states_without_stopping(self):
        self.prepare()
        good = urllib.parse.urlsplit(self.callback())
        good_path = good.path+'?'+good.query
        bad_path = good.path+'?'+urllib.parse.urlsplit(self.callback(state='wrong')).query
        result = self.run_listener([(good_path,['evil.invalid']),
                                         (good_path,['127.0.0.1:48731','127.0.0.1:48731']),
                                         (bad_path,['127.0.0.1:48731']),
                                         (good_path,['127.0.0.1:48731'])])
        self.assertTrue(result['media_write'])
        self.assertEqual([r.send_response.call_args.args[0] for r in self.listener_responses],[400,400,400,200])
        self.assertEqual(len(self.client.calls),1)

    def test_listener_failed_exchange_retains_pending_and_accepts_next_fresh_code(self):
        self.prepare()
        good = urllib.parse.urlsplit(self.callback())
        callback_path = good.path+'?'+good.query
        original = self.client._http
        attempts = []
        def transport(*args,**kwargs):
            attempts.append(1)
            if len(attempts)==1:
                self.assertIsNotNone(self.pending.value)
                self.client._safe_oauth_error={'oauth_error':'invalid_grant','expired':True}
                raise authmod.XClientError('X API rejected the request (HTTP 400)',status=400)
            return original(*args,**kwargs)
        with patch.object(self.client,'_http',side_effect=transport):
            result = self.run_listener([(callback_path,['127.0.0.1:48731']),
                                             (callback_path,['127.0.0.1:48731'])])
        self.assertTrue(result['media_write'])
        self.assertEqual([r.send_response.call_args.args[0] for r in self.listener_responses],[400,200])
        self.assertIn(b'href="/authorize"',self.listener_responses[0].wfile.getvalue())
        self.assertEqual(self.listener_messages[1]['oauth_error'],'invalid_grant')
        self.assertTrue(self.listener_messages[1]['expired'])
        self.assertNotIn('dummy-code',json.dumps(self.listener_messages))

    def test_listener_timeout_keeps_same_pending_and_authorization_redirect(self):
        prepared = self.prepare()
        before = self.pending.read()
        ticks = iter([0,1,901])
        with self.assertRaises(authmod.XClientError):
            self.run_listener([('/authorize',['127.0.0.1:48731'])],clock=lambda:next(ticks))
        self.assertEqual(self.pending.value,before)
        self.assertEqual(self.client.calls,[])
        self.assertTrue(self.listener_server.closed)
        response = self.listener_responses[0]
        self.assertEqual(response.send_response.call_args.args[0],302)
        self.assertIn(unittest.mock.call('Location',prepared['authorization_url']),response.send_header.call_args_list)

    def test_listener_port_collision_does_not_change_pending_or_emit_ready(self):
        self.prepare()
        before = self.pending.read()
        emitted = []
        with patch.object(authmod,'CallbackHTTPServer',side_effect=OSError('dummy busy port')),self.assertRaises(authmod.XClientError):
            authmod.listen(self.auth,emit=emitted.append)
        self.assertEqual(emitted,[])
        self.assertEqual(self.pending.value,before)
        self.assertEqual(self.client.calls,[])

    def test_oauth_error_diagnostics_only_emit_allowlisted_enum_and_expiry_boolean(self):
        for enum,expected in [('invalid_grant','invalid_grant'),('dummy-secret-in-error','unclassified')]:
            with self.subTest(enum=enum):
                client = DummyClient(self.primary,self.events)
                body = json.dumps(dict(error=enum,error_description='dummy-code and dummy-token have expired')).encode()
                error = urllib.error.HTTPError('https://api.x.com/2/oauth2/token',400,'Bad Request',{},io.BytesIO(body))
                client.opener = unittest.mock.Mock(side_effect=error)
                authmod.safe_oauth_diagnostics(client)
                wrapped = client.opener
                authmod.safe_oauth_diagnostics(client)
                self.assertIs(client.opener,wrapped)
                with self.assertRaises(urllib.error.HTTPError):
                    client.opener(urllib.request.Request('https://api.x.com/2/oauth2/token'),timeout=30)
                self.assertEqual(client._safe_oauth_error,dict(oauth_error=expected,expired=True))
                self.assertNotIn('dummy-code',json.dumps(client._safe_oauth_error))
                self.assertNotIn('dummy-token',json.dumps(client._safe_oauth_error))

    def test_cli_listen_only_authorizes(self):
        with patch.object(authmod,'DurableMediaAuth',return_value=self.auth), \
                patch.object(authmod,'listen') as listener:
            self.assertEqual(authmod.main(['listen']),0)
        listener.assert_called_once_with(self.auth)

    def test_legacy_send_option_is_rejected_before_credentials_are_opened(self):
        for command in ('listen', 'exchange'):
            with self.subTest(command=command), patch.object(authmod, 'DurableMediaAuth') as factory, \
                    patch('sys.stderr', new_callable=io.StringIO), self.assertRaises(SystemExit) as error:
                authmod.main([command, '--send-approved'])
            self.assertEqual(error.exception.code, 2)
            factory.assert_not_called()

    def test_prepared_reconnect_is_not_skipped_for_cached_media_scope(self):
        self.primary.value['scopes'] = authmod.MEDIA_SCOPES
        self.prepare()
        callback = urllib.parse.urlsplit(self.callback())
        result = self.run_listener([(callback.path+'?'+callback.query, ['127.0.0.1:48731'])])
        self.assertTrue(result['media_write'])
        self.assertNotIn('reused_existing_grant', result)
        self.assertEqual(len(self.client.calls), 1)
        self.assertIsNone(self.pending.value)

    def test_completed_listen_reuses_grant_without_opening_a_port_or_network(self):
        self.primary.value['scopes'] = authmod.MEDIA_SCOPES
        emitted = []
        with patch.object(authmod, 'CallbackHTTPServer') as server:
            result = authmod.listen(self.auth, emit=emitted.append)
        self.assertTrue(result['reused_existing_grant'])
        server.assert_not_called()
        self.assertEqual(self.client.calls, [])

    def test_cached_scope_does_not_imply_a_valid_account(self):
        self.primary.value.update(account='someoneelse', scopes=authmod.MEDIA_SCOPES)
        with patch.object(authmod, 'CallbackHTTPServer') as server, self.assertRaises(authmod.XClientError):
            authmod.listen(self.auth)
        server.assert_not_called()
        self.assertEqual(self.client.calls, [])

    def test_pending_target_matches_existing_private_connection_without_opening_it(self):
        self.pending.target = 'Codex/TradingReflections/X/rexy69492164'
        with patch.object(authmod, 'WindowsVault', return_value=self.pending) as vault:
            instance = authmod.DurableMediaAuth(client=self.client)
        vault.assert_called_once_with(authmod.ACCOUNT)
        self.assertEqual(instance.pending_vault.target, 'Codex/TradingReflections/X/rexy69492164/PendingMediaOAuth')
        self.assertEqual(self.client.calls, [])
        self.assertEqual(self.pending.writes, [])

    def test_default_and_explicit_registered_ports_derive_every_request_value(self):
        self.assertEqual(authmod.REGISTERED_CALLBACK,'http://127.0.0.1:48731/callback')
        for port in (48731,48737,48749,48757,8766):
            with self.subTest(port=port):
                uri=f'http://127.0.0.1:{port}/callback'
                self.pending.value=None
                self.auth=authmod.DurableMediaAuth(client=self.client,pending_vault=self.pending,
                                                  now=lambda:1000.,redirect_uri=uri)
                prepared=self.prepare()
                self.assertEqual(urllib.parse.parse_qs(urllib.parse.urlsplit(prepared['authorization_url']).query)['redirect_uri'],[uri])
                callback=urllib.parse.urlsplit(self.callback())
                result=self.run_listener([(callback.path+'?'+callback.query,[f'127.0.0.1:{port}'])])
                self.assertTrue(result['media_write'])
                self.assertEqual(self.listener_server.address,('127.0.0.1',port))
                self.assertEqual(self.listener_messages[0]['port'],port)
                self.assertEqual(self.client.calls[-1][2]['payload']['redirect_uri'],uri)
                # Keep this test's next subcase on the authorization path rather than grant reuse.
                self.primary.value.pop('scopes',None)

    def test_legacy_pending_is_not_changed_until_explicit_reset(self):
        legacy=authmod.DurableMediaAuth(client=self.client,pending_vault=self.pending,
                                         now=lambda:1000.,redirect_uri='http://127.0.0.1:8766/callback')
        old_link=legacy.prepare()
        before=self.pending.read()
        original_credentials=self.primary.read()
        with self.assertRaisesRegex(authmod.XClientError,'reset-pending'):
            self.prepare()
        self.assertEqual(self.pending.read(),before)
        self.assertEqual(self.primary.writes,[])
        result=self.auth.reset_pending()
        self.assertTrue(result['official_credentials_unchanged'])
        self.assertIsNone(self.pending.value)
        self.assertEqual(self.primary.read(),original_credentials)
        new_link=self.prepare()
        self.assertNotEqual(old_link['authorization_url'],new_link['authorization_url'])
        self.assertEqual(self.pending.value['redirect_uri'],authmod.REGISTERED_CALLBACK)

    def test_unregistered_callback_is_rejected_before_reading_vault(self):
        with self.assertRaises(authmod.XClientError):
            authmod.DurableMediaAuth(client=self.client,pending_vault=self.pending,
                                     redirect_uri='http://127.0.0.1:8767/callback')
        self.assertIsNone(self.pending.value)
        self.assertEqual(self.client.calls,[])

    def test_cli_explicit_callback_and_reset_commands_are_scoped(self):
        uri='http://127.0.0.1:48749/callback'
        for command in ('prepare','listen','exchange'):
            with self.subTest(command=command),patch.object(authmod,'DurableMediaAuth',return_value=unittest.mock.Mock()) as factory, \
                    patch.object(authmod,'listen'),patch.object(authmod.sys.stdin,'isatty',return_value=True), \
                    patch.object(authmod.getpass,'getpass',return_value='dummy-url'), \
                    patch('sys.stdout',new_callable=io.StringIO):
                fake=factory.return_value
                fake.prepare.return_value={}
                fake.exchange.return_value={}
                self.assertEqual(authmod.main([command,'--redirect-uri',uri]),0)
                factory.assert_called_once_with(redirect_uri=uri)
        self.prepare()
        before=self.primary.read()
        with patch.object(authmod,'DurableMediaAuth',return_value=self.auth),patch('sys.stdout',new_callable=io.StringIO):
            self.assertEqual(authmod.main(['reset-pending']),0)
        self.assertIsNone(self.pending.value)
        self.assertEqual(self.primary.read(),before)


if __name__ == '__main__':
    unittest.main()
