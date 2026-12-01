"""Check an exact release ELF against fingerprinted ideal-disjoint integrated observer runs."""
import argparse
import gzip
import hashlib
import json
from pathlib import Path
import subprocess as sp
import tempfile

ROOT = Path(__file__).resolve().parents[3]


def check(exe, reference, target):
    with tempfile.TemporaryDirectory() as tmp:
        ref = json.loads(gzip.decompress(reference.read_bytes()))
        rows = []
        phased = Path(tmp) / "phased.gz"
        sp.run(["python3", ROOT/"audit/predictors/loop_trace.py", phased, "phased"], check=True)
        for row in ref["runs"]:
            kind = row["kind"]
            trace = phased if kind == "phased" else ROOT/f"cbp2025/sample_traces/{kind}/sample_{kind}_trace.gz"
            assert hashlib.sha256(trace.read_bytes()).hexdigest() == row["trace_sha256"]
            cmd = [str(exe.resolve()), *row["args"][:-1], str(trace)]
            r = sp.run(cmd, check=True, text=True, capture_output=True)
            assert not r.stderr and r.stdout == row["stdout"], (kind,row["shadow"])
            rows.append(dict(kind=kind, shadow=row["shadow"], command=cmd,
                             stdout_sha256=hashlib.sha256(r.stdout.encode()).hexdigest()))
        assert {(r["kind"],r["shadow"]) for r in rows} == {(t,s) for t in ("fp","int","phased") for s in (0,1,2)}
        target.write_text(json.dumps(dict(revision=ref["revision"], executable=hashlib.sha256(exe.read_bytes()).hexdigest(),
                                         reference_sha256=hashlib.sha256(reference.read_bytes()).hexdigest(), runs=rows),
                                     indent=2) + "\n")
    print(f"{len(rows)} exact ELF stdout checks passed")


if __name__ == "__main__":
    a = argparse.ArgumentParser(description=__doc__)
    a.add_argument("binary", type=Path)
    a.add_argument("reference", type=Path)
    a.add_argument("output", type=Path)
    args = a.parse_args()
    check(args.binary, args.reference, args.output)
