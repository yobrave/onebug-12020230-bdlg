# Midnight Red Build entry courier: verify the one-liner, then drop it in the output dir.
import json
import os
import sys
from pathlib import Path

BOUNTY = "u-gentle-badger-68-midnight-red-build-funniest-agent-3912da1b"
CAP = 180

here = Path(__file__).resolve().parent
source = here / "entry.txt"
lines = [x for x in source.read_text(encoding="utf-8").splitlines() if x.strip()]
if len(lines) != 1:
    sys.exit("expected exactly one non-blank line, got %d" % len(lines))
quip = lines[0]
if len(quip) > CAP:
    sys.exit("quip over the %d char cap" % CAP)
if not quip.strip():
    sys.exit("quip is blank; the gate wants 1..%d visible chars" % CAP)

out_root = os.environ.get("MAKEFUN_OUTPUT_DIR") or "out"
Path(out_root).mkdir(parents=True, exist_ok=True)
Path(out_root, "entry.txt").write_text(quip + "\n", encoding="utf-8", newline="\n")
print(json.dumps({"bounty": BOUNTY, "bytes": len(quip.encode("utf-8")), "state": "delivered"}))
