#!/usr/bin/env python3
import json
import os
import subprocess
import sys

try:
    data = json.load(sys.stdin)
except Exception:
    data = {}

project = os.path.basename(data.get("cwd") or "") or "session"
text = " ".join((data.get("last_assistant_message") or "Done").split())
snippet = (text[:120] + "...") if len(text) > 120 else text

subprocess.run(
    [
        "curl",
        "-s",
        "-K",
        os.path.expanduser("~/.config/ntfy.curl"),
        "-d",
        f"Claude Finished ({project}): {snippet}",
        "https://ntfy.mandula.cz/AI",
    ],
    stdout=subprocess.DEVNULL,
    stderr=subprocess.DEVNULL,
    check=False,
)
