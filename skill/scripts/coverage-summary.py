#!/usr/bin/env python3
"""Summarize NODE_V8_COVERAGE output for one JS file.

Usage: coverage-summary.py <coverage-dir> <substring-of-target-path>
Prints function counts: total, executed, never called, and the executed
function names sorted by body size. Never dumps source into the report.
"""
import glob
import json
import sys


def main() -> int:
    if len(sys.argv) != 3:
        print(__doc__)
        return 2
    cov_dir, needle = sys.argv[1], sys.argv[2]
    seen = {}
    for path in glob.glob(cov_dir.rstrip("/") + "/*.json"):
        with open(path) as fh:
            data = json.load(fh)
        for result in data.get("result", []):
            if needle not in result.get("url", ""):
                continue
            for fn in result.get("functions", []):
                if not fn.get("ranges"):
                    continue
                first = fn["ranges"][0]
                key = (first["startOffset"], first["endOffset"])
                prev = seen.get(key)
                count = first["count"]
                if prev is None or count > prev[0]:
                    seen[key] = (count, fn.get("functionName") or "(anonymous)")
    if not seen:
        print("no coverage matched", needle)
        return 1
    executed = [(e - s, name) for (s, e), (count, name) in seen.items() if count > 0]
    dead = [name for (count, name) in seen.values() if count == 0]
    # The top level script range spans the whole file; drop the single largest.
    executed.sort(reverse=True)
    if executed:
        executed = executed[1:]
    print(f"functions total {len(seen)} executed {len(executed)} never called {len(dead)}")
    print(f"decoy candidate ratio {len(dead) / len(seen):.1%}")
    print("executed functions by body size:")
    for size, name in sorted(executed):
        print(f"  {size:>7}  {name}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
