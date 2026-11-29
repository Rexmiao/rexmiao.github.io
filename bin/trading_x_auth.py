#!/usr/bin/env python3
"""Reconnect X media permissions only when needed; never publish a post.

prepare never opens a socket or requests a token. exchange reads the full callback
from hidden stdin and retains its code only in memory. listen exchanges immediately
in the callback handler. Existing tokens and pending PKCE stay in Windows Credential
Manager. Normal image publishing reuses those credentials through trading_x_images.
Importing this module performs no credential access or network request.
"""
from __future__ import annotations

import argparse
import base64
import getpass
import hashlib
from http.server import BaseHTTPRequestHandler
import json
import math
import re
import secrets
import sys
import time
import urllib.parse
import urllib.error

from trading_x_client import CallbackHTTPServer, MEDIA_SCOPES, WindowsVault, XClient, XClientError, callback_values

ACCOUNT = 'Rexy69492164'
REGISTERED_CALLBACKS = tuple(f'http://127.0.0.1:{port}/callback' for port in (48731, 48737, 48749, 48757, 8766))
REGISTERED_CALLBACK = REGISTERED_CALLBACKS[0]
PENDING_TTL = 24 * 60 * 60
OAUTH_ERRORS = frozenset({'invalid_grant', 'invalid_request', 'invalid_client', 'invalid_scope',
                          'unauthorized_client', 'unsupported_grant_type'})


def authorization_url(value):
    challenge = base64.urlsafe_b64encode(hashlib.sha256(value['verifier'].encode('ascii')).digest()).rstrip(b'=').decode('ascii')
    return 'https://x.com/i/oauth2/authorize?' + urllib.parse.urlencode(
        dict(response_type='code', client_id=value['client_id'], redirect_uri=value['redirect_uri'],
             scope=MEDIA_SCOPES, state=value['state'], code_challenge=challenge,
             code_challenge_method='S256'))


def safe_oauth_diagnostics(client):
    """Keep only an allowlisted enum and expiry boolean from token HTTP 400."""
    if getattr(client, '_safe_oauth_diagnostics_installed', False):
        return
    original = client.opener
    def opener(request, **kwargs):
        client._safe_oauth_error = None
        try:
            return original(request, **kwargs)
        except urllib.error.HTTPError as error:
            if error.code == 400 and request.full_url == 'https://api.x.com/2/oauth2/token':
                try:
                    raw = error.read(16385)
                    value = json.loads(raw.decode('utf-8')) if len(raw) <= 16384 else None
                    if isinstance(value, dict):
                        enum = value.get('error')
                        description = value.get('error_description')
                        client._safe_oauth_error = dict(
                            oauth_error=enum if isinstance(enum, str) and enum in OAUTH_ERRORS else 'unclassified',
                            expired=isinstance(description, str) and bool(re.search(r'\bexpired\b', description, re.I)))
                except (ValueError, UnicodeError, OSError):
                    pass
            raise
    client.opener = opener
    client._safe_oauth_diagnostics_installed = True


class DurableMediaAuth:
    def __init__(self, *, client=None, pending_vault=None, now=None, redirect_uri=REGISTERED_CALLBACK):
        if redirect_uri not in REGISTERED_CALLBACKS:
            raise XClientError('Select one of the explicitly registered callback URIs')
        self.redirect_uri = redirect_uri
        self.client = client if client is not None else XClient(ACCOUNT)
        self.now = now or time.time
        if self.client.account.casefold() != ACCOUNT.casefold():
            raise XClientError('Use the approved X account')
        if pending_vault is None:
            pending_vault = WindowsVault(ACCOUNT)
            pending_vault.target += '/PendingMediaOAuth'
        self.pending_vault = pending_vault

    def _client_id(self):
        stored = self.client._stored()
        client_id = stored.get('client_id')
        if (not isinstance(client_id, str)
                or not re.fullmatch(r'[A-Za-z0-9._~+/=:-]{8,512}', client_id)):
            raise XClientError('The existing X connection has no valid public client ID')
        return client_id

    def _validate_pending(self, value, client_id, *, permit_expired=False):
        if isinstance(value, dict) and value.get('redirect_uri') in REGISTERED_CALLBACKS and value['redirect_uri'] != self.redirect_uri:
            raise XClientError('Pending authorization uses another registered callback; run reset-pending explicitly before changing URI')
        try:
            if not isinstance(value, dict):
                raise ValueError()
            if (value.get('schema_version') != 1 or value.get('account') != ACCOUNT
                    or value.get('client_id') != client_id
                    or value.get('redirect_uri') != self.redirect_uri
                    or value.get('required_scopes') != MEDIA_SCOPES):
                raise ValueError()
            if (not isinstance(value.get('verifier'), str)
                    or not re.fullmatch(r'[A-Za-z0-9_-]{43,128}', value['verifier'])
                    or not isinstance(value.get('state'), str)
                    or not re.fullmatch(r'[A-Za-z0-9_-]{32,128}', value['state'])):
                raise ValueError()
            created, expires = value['created_utc'], value['expires_utc']
            if (isinstance(created, bool) or isinstance(expires, bool)
                    or not isinstance(created, (int, float)) or not isinstance(expires, (int, float))
                    or not math.isfinite(created) or not math.isfinite(expires)
                    or expires != created + PENDING_TTL or created > self.now() + 60):
                raise ValueError()
            if not permit_expired and expires <= self.now():
                raise XClientError('The pending authorization expired; prepare a fresh link before authorizing')
            return value
        except (KeyError, TypeError, ValueError):
            raise XClientError('The pending OS-vault authorization is invalid; do not use an old link') from None

    def pending(self):
        value = self.pending_vault.read()
        if value is None:
            raise XClientError('Prepare the durable authorization before requesting a new X code')
        return self._validate_pending(value, self._client_id())

    def prepare(self):
        client_id = self._client_id()
        value = self.pending_vault.read()
        reused = False
        if value is not None:
            value = self._validate_pending(value, client_id, permit_expired=True)
            reused = value['expires_utc'] > self.now()
        if not reused:
            created = self.now()
            value = dict(schema_version=1, account=ACCOUNT, client_id=client_id,
                         redirect_uri=self.redirect_uri, required_scopes=MEDIA_SCOPES,
                         verifier=secrets.token_urlsafe(64), state=secrets.token_urlsafe(32),
                         created_utc=created, expires_utc=created + PENDING_TTL)
            self.pending_vault.write(value)
        return dict(status='authorization_required', authorization_url=authorization_url(value),
                    pending_expires_utc=value['expires_utc'], reused_pending=reused)

    def exchange(self, callback_url):
        pending = self.pending()
        if (not isinstance(callback_url, str) or not callback_url or len(callback_url) > 8192
                or callback_url != callback_url.strip()
                or any(char in callback_url for char in '\r\n\t\x00')):
            raise XClientError('Supply the current full authorization redirect URL through hidden input')
        try:
            parsed = urllib.parse.urlsplit(callback_url)
            expected = urllib.parse.urlsplit(self.redirect_uri)
            if ((parsed.scheme, parsed.netloc, parsed.path) != (expected.scheme, expected.netloc, expected.path)
                    or parsed.fragment):
                raise ValueError()
            returned = callback_values(parsed.path + '?' + parsed.query, pending['state'])
            if returned is None:
                raise ValueError()
        except (ValueError, UnicodeError):
            raise XClientError('This redirect does not match the durable authorization; do not reuse an old callback') from None
        if returned.get('denied'):
            raise XClientError('X authorization was declined')
        previous = self.client._stored()
        response = self.client._http('POST', '/oauth2/token', form=True,
                                    payload=dict(grant_type='authorization_code', code=returned['code'],
                                                 client_id=pending['client_id'], redirect_uri=self.redirect_uri,
                                                 code_verifier=pending['verifier']))
        credential = self.client._tokens(response, dict(account=ACCOUNT, client_id=pending['client_id']),
                                          required_scopes=MEDIA_SCOPES)
        identity = self.client._me(credential['access_token'])
        if (identity.get('username', '').casefold() != ACCOUNT.casefold()
                or (previous.get('user_id') is not None and previous['user_id'] != identity.get('id'))):
            raise XClientError('The authorized X account does not match the existing approved account')
        credential['user_id'] = identity['id']
        self.client.vault.write(credential)
        self.client._identity = identity
        self.pending_vault.delete()
        return dict(connected=True, username=identity['username'], media_write=True, pending_removed=True)

    def reset_pending(self):
        self.pending_vault.delete()
        return dict(pending_removed=True, official_credentials_unchanged=True)


def listen(auth, *, now=None, timeout=900, emit=None):
    """Exchange inside the callback handler, before browser/chat delays can expire it."""
    emit = emit or (lambda value: print(json.dumps(value), flush=True))
    status = auth.client.status() if auth.pending_vault.read() is None else {}
    if status.get('connected') and status.get('media_write'):
        result = dict(connected=True, username=ACCOUNT, media_write=True, reused_existing_grant=True)
        emit(result)
        return result
    pending = auth.pending()  # Never replace state for an existing public link.
    url = authorization_url(pending)
    safe_oauth_diagnostics(auth.client)
    monotonic = now or time.monotonic
    outcome = {}
    registered = urllib.parse.urlsplit(auth.redirect_uri)
    port = registered.port
    expected_host = registered.netloc

    class Handler(BaseHTTPRequestHandler):
        timeout = 5
        def log_message(self, *args):
            pass
        def reply(self, status, message):
            body = message.encode('utf-8')
            try:
                self.send_response(status)
                self.send_header('Content-Type', 'text/html; charset=utf-8')
                self.send_header('Content-Length', str(len(body)))
                self.send_header('Cache-Control', 'no-store')
                self.send_header('Referrer-Policy', 'no-referrer')
                self.end_headers()
                self.wfile.write(body)
            except OSError:
                pass  # Closing the browser cannot undo a saved successful grant.
        def do_GET(self):
            if self.headers.get_all('Host', []) != [expected_host]:
                self.reply(400, '本机回调地址校验失败。')
                return
            if self.path == '/authorize':
                self.send_response(302)
                self.send_header('Location', url)
                self.send_header('Cache-Control', 'no-store')
                self.send_header('Referrer-Policy', 'no-referrer')
                self.end_headers()
                return
            if self.path == '/':
                self.reply(200, 'X 图片授权接收已就绪。请使用 Codex 提供的授权链接。')
                return
            try:
                value = callback_values(self.path, pending['state'])
            except (ValueError, UnicodeError):
                value = None
            if value is None:
                self.reply(400, '本次授权地址校验失败。<p><a href="/authorize">重新授权</a></p>')
                return
            if value.get('denied'):
                self.reply(403, '本次授权已取消。')
                emit(dict(status='authorization_declined'))
                return
            try:
                result = auth.exchange(registered.scheme + '://' + expected_host + self.path)
            except XClientError as error:
                detail = getattr(auth.client, '_safe_oauth_error', None) or {}
                emit(dict(status='authorization_failed', http_status=error.status, error=str(error), **detail))
                self.reply(400, '本次授权交换未完成，请回到 Codex 查看结果。<p><a href="/authorize">重新授权</a></p>')
                return
            outcome.update(result)
            emit(result)
            self.reply(200, 'X 图片授权已完成。请回到 Codex 继续已确认的发布流程。')

    try:
        with CallbackHTTPServer((registered.hostname, port), Handler) as server:
            server.timeout = 1
            emit(dict(status='callback_listener_ready', port=port, authorization_url=url,
                      pending_in_os_vault=True))
            deadline = monotonic() + timeout
            while not outcome and monotonic() < deadline:
                server.handle_request()
    except OSError:
        raise XClientError('The callback could not exclusively bind port ' + str(port) + '; preserve the program using it') from None
    if not outcome:
        raise XClientError('The callback listener timed out; pending authorization remains in the OS vault for restart')
    return outcome


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest='command', required=True)
    prepare = sub.add_parser('prepare')
    prepare.add_argument('--redirect-uri', default=REGISTERED_CALLBACK, choices=REGISTERED_CALLBACKS)
    exchange = sub.add_parser('exchange')
    exchange.add_argument('--redirect-uri', default=REGISTERED_CALLBACK, choices=REGISTERED_CALLBACKS)
    listener = sub.add_parser('listen')
    listener.add_argument('--redirect-uri', default=REGISTERED_CALLBACK, choices=REGISTERED_CALLBACKS)
    sub.add_parser('reset-pending')
    args = parser.parse_args(argv)
    try:
        auth = DurableMediaAuth(redirect_uri=getattr(args, 'redirect_uri', REGISTERED_CALLBACK))
        if args.command == 'prepare':
            print(json.dumps(auth.prepare()), flush=True)
        elif args.command == 'reset-pending':
            print(json.dumps(auth.reset_pending()), flush=True)
        elif args.command == 'listen':
            listen(auth)
        else:
            auth.pending()  # Ensure recovery state exists before inviting a fresh 30-second code.
            if not sys.stdin.isatty():
                raise XClientError('Use a TTY for hidden callback input; do not put codes in arguments or files')
            print(json.dumps(dict(status='ready_for_hidden_callback', pending_in_os_vault=True)), flush=True)
            callback_url = getpass.getpass('Current callback URL (hidden): ')
            result = auth.exchange(callback_url)
            print(json.dumps(result), flush=True)
        return 0
    except XClientError as error:
        print(json.dumps(dict(error=str(error), http_status=error.status, ambiguous=error.ambiguous)), flush=True)
        return 1


if __name__ == '__main__':
    raise SystemExit(main())
