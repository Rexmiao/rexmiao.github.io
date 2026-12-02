#!/usr/bin/env python3
"""Bound complete lychee scans while preserving the existing checker policy."""
import argparse
import subprocess
import time


def check_with_retries(initial_exit_code, sources, *, runner=subprocess.run, sleeper=time.sleep):
    if initial_exit_code is None or not isinstance(initial_exit_code, int):
        raise ValueError("The initial checker result is required")
    if not 0 <= initial_exit_code <= 255 or not sources:
        raise ValueError("A valid checker result and nonempty source list are required")
    if initial_exit_code == 0:
        return 0
    status = initial_exit_code
    command = [
        "lychee", "--scheme", "http", "--scheme", "https",
        "--max-concurrency", "2", "--max-retries", "4",
        "--retry-wait-time", "5", "--timeout", "40", "--verbose", "--no-progress",
        *sources,
    ]
    for attempt in range(1, 4):
        print(f"Retrying complete source-link scan ({attempt}/3)", flush=True)
        sleeper(attempt * 10)
        status = runner(command, check=False).returncode
        if status == 0:
            return 0
    return status


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--initial-exit-code", type=int, required=True)
    parser.add_argument("sources", nargs="+")
    args = parser.parse_args()
    try:
        return check_with_retries(args.initial_exit_code, args.sources)
    except (ValueError, OSError) as error:
        parser.exit(1, f"Source-link verification could not complete: {error}\n")


if __name__ == "__main__":
    raise SystemExit(main())
