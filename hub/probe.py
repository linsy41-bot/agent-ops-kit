"""A cooperative receiver must return a matching challenge and a reply."""
import json
import secrets
import subprocess
import sys

if sys.argv[1:] == ["--echo"]:
    print(json.dumps({"started": True, "nonce": input(), "reply": "probe received"}))
else:
    if not sys.argv[1:]:
        raise SystemExit("provide a receiver command")
    nonce = secrets.token_hex(16)
    try:
        result = subprocess.run(sys.argv[1:], input=nonce + "\n", capture_output=True,
                                text=True, timeout=30, check=True)
        data = json.loads(result.stdout)
        ok = (data["started"] is True and data["nonce"] == nonce and
              isinstance(data["reply"], str) and bool(data["reply"].strip()))
    except (OSError, ValueError, KeyError, TypeError, subprocess.SubprocessError):
        ok = False
    print("delivered" if ok else "unconfirmed")
    raise SystemExit(0 if ok else 1)
