"""Run from repository root, passing the disposable build with defer.patch and an output .gz."""
import gzip
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys

binary, output = map(Path, sys.argv[1:])
binary = binary.resolve()
raw = [{"sha256": hashlib.sha256(binary.read_bytes()).hexdigest(),
        "policy": "BFETCH_AUDIT_DEFER present enables deferred updates; otherwise stock ordering"}]
for mode in ("core", "oracle"):
    for period in (0, 64):
        for deferred in (False, True):
            argv = [str(binary), "-b", "-N", "-B", mode, "-K",
                    f"brtc=4096,mht=2048,width=4,probe={period}",
                    "cbp2025/sample_traces/int/sample_int_trace.gz"]
            env = os.environ.copy()
            env.pop("BFETCH_AUDIT_DEFER", None)
            if deferred:
                env["BFETCH_AUDIT_DEFER"] = "1"
            p = subprocess.run(argv, env=env, capture_output=True, text=True, check=True)
            assert "instructions = 997301\n" in p.stdout
            raw.append(dict(mode=mode, period=period, deferred=deferred, argv=argv,
                            stdout=p.stdout, stderr=p.stderr, exit_code=p.returncode))
with output.open("xb") as out:
    out.write(gzip.compress(json.dumps(raw).encode(), mtime=0))
