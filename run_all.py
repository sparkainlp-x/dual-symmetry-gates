# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""One-command replication for Dual Symmetry Gates. Classical toy only.

Run: python3 run_all.py [--verbose]

Runs all four audits (base, make100, deep, round3) on their frozen fresh
seed sets plus every test file, prints the verdict table against the
expected scores, and exits nonzero on any mismatch. Each audit rewrites
its own results.json, exactly as running it directly would.
"""
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
VERBOSE = "--verbose" in sys.argv[1:]

# (label, audit cwd relative to repo root, audit file, expected score per set)
AUDITS = [
    ("base", ".", "audit.py", "13/13"),
    ("make100", "make100", "audit.py", "13/13"),
    ("deep", "deep", "audit.py", "15/15"),
    ("round3", "round3", "audit.py", "24/24"),
]

# (label, cwd, argv after the interpreter)
TESTS = [
    ("test_gate.py", ".", ["-c",
     "import test_gate; "
     "fns = [getattr(test_gate, n) for n in dir(test_gate) "
     "if n.startswith('test_')]; "
     "[f() for f in fns]; print(f'{len(fns)}/{len(fns)} pass')"]),
    ("make100/test_audit.py", "make100", ["test_audit.py"]),
    ("deep/test_audit.py", "deep", ["test_audit.py"]),
    ("round3/test_audit.py", "round3", ["test_audit.py"]),
]


def run(cwd, argv):
    proc = subprocess.run(
        [sys.executable] + argv,
        cwd=os.path.join(HERE, cwd),
        capture_output=True, text=True,
    )
    if VERBOSE:
        print(proc.stdout, end="")
        print(proc.stderr, end="", file=sys.stderr)
    return proc


def parse_scores(label, stdout):
    """Return the two seed-set scores an audit printed, or []."""
    if label == "base":
        return re.findall(r"== set_[AB] score (\d+/\d+) ==", stdout)
    if label == "make100":
        return [f"{a}/{b}" for a, b in
                re.findall(r"^[AB] (\d+) / (\d+) ", stdout, re.M)]
    return re.findall(r"^[AB] (\d+/\d+) \{", stdout, re.M)


def main():
    rows = []
    ok_all = True

    for label, cwd, audit, expected in AUDITS:
        proc = run(cwd, [audit])
        scores = parse_scores(label, proc.stdout)
        ok = (proc.returncode == 0 and len(scores) == 2
              and all(s == expected for s in scores))
        ok_all &= ok
        got = " + ".join(scores) if scores else "no score parsed"
        rows.append((label, f"{expected} + {expected}", got,
                     "PASS" if ok else "FAIL"))
        if not ok and not VERBOSE:
            print(proc.stdout, end="")
            print(proc.stderr, end="", file=sys.stderr)

    for label, cwd, argv in TESTS:
        proc = run(cwd, argv)
        ok = proc.returncode == 0
        ok_all &= ok
        last = proc.stdout.strip().splitlines()[-1] if proc.stdout.strip() else ""
        rows.append((label, "exit 0", last or f"exit {proc.returncode}",
                     "PASS" if ok else "FAIL"))
        if not ok and not VERBOSE:
            print(proc.stdout, end="")
            print(proc.stderr, end="", file=sys.stderr)

    width = max(len(r[0]) for r in rows)
    print()
    print(f"{'check':<{width}}  {'expected':<14} {'got':<22} verdict")
    print("-" * (width + 46))
    for label, expected, got, verdict in rows:
        print(f"{label:<{width}}  {expected:<14} {got:<22} {verdict}")
    print()
    print("ALL PASS — scores match the frozen record." if ok_all
          else "MISMATCH — a score or test disagrees with the record.")
    return 0 if ok_all else 1


if __name__ == "__main__":
    sys.exit(main())
