#!/usr/bin/env python3
"""Ask GPT-6 Luna for a greeting in a fresh session every hour."""

import subprocess
import time
from datetime import datetime

MODEL = "gpt-6-luna"
EFFORT = "low"
INTERVAL_SECONDS = 60 * 60


def greet():
    timestamp = datetime.now().astimezone().isoformat(timespec="seconds")
    print(f"[{timestamp}] {MODEL} (reasoning effort: {EFFORT})", flush=True)
    result = subprocess.run(
        [
            "codex", "exec", "--ephemeral", "--skip-git-repo-check",
            "--model", MODEL, "--effort", EFFORT,
            "Say hi and state the model you are using.",
        ],
        stdin=subprocess.DEVNULL,
        text=True,
        capture_output=True,
    )
    if result.stdout.strip():
        print(result.stdout.strip(), flush=True)
    if result.returncode:
        if result.stderr.strip():
            print(result.stderr.strip(), flush=True)
        print(f"Greeting failed (exit {result.returncode}).", flush=True)


def main():
    try:
        while True:
            started = time.monotonic()
            try:
                greet()
            except OSError as error:
                print(f"Could not run codex: {error}", flush=True)
            time.sleep(max(0, INTERVAL_SECONDS - (time.monotonic() - started)))
    except KeyboardInterrupt:
        print("\nStopped.")


if __name__ == "__main__":
    main()
