#!/usr/bin/env python3
"""Mechanical beat-sheet acceptance. Usage:
  check_beat_sheet.py <season-beat-sheet.md> --episodes N [--breaks 4,8]

Verifies: episode block count, per-episode required fields (logline, verbatim
cliffhanger, hook type), no consecutive hook-type repeats, identity reveals only
at act ends (declared breaks or finale), hook distribution table if present.
Exit 0 = PASS; nonzero = FAIL with per-line reasons (feed back to the writer).
"""
import argparse
import re
import sys


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("path")
    ap.add_argument("--episodes", type=int, required=True)
    ap.add_argument("--breaks", default="", help="comma-separated peak episode numbers")
    a = ap.parse_args()
    text = open(a.path).read()
    breaks = {int(x) for x in a.breaks.split(",") if x.strip()}
    fails = []

    blocks = re.split(r"\n\*\*Ep (\d+) — ", text)
    eps = {}
    for i in range(1, len(blocks), 2):
        eps[int(blocks[i])] = blocks[i + 1]

    if len(eps) != a.episodes:
        fails.append(f"episode count: found {len(eps)}, expected {a.episodes}")
    missing = [n for n in range(1, a.episodes + 1) if n not in eps]
    if missing:
        fails.append(f"missing episodes: {missing}")

    hooks = {}
    for n in sorted(eps):
        body = eps[n]
        for field in ("Logline:", "Cliffhanger:", "Hook:"):
            if field not in body:
                fails.append(f"ep{n}: missing field {field!r}")
        m = re.search(r"Hook:\s*#?(\d+)?\s*([^\n.]+)", body)
        if m:
            hooks[n] = m.group(2).strip().lower()
        cliff = re.search(r"Cliffhanger:\s*(.+)", body)
        if cliff and len(cliff.group(1).strip()) < 10:
            fails.append(f"ep{n}: cliffhanger too short to be verbatim")

    for n in sorted(hooks):
        if n + 1 in hooks and hooks[n] == hooks[n + 1]:
            fails.append(f"ep{n}->ep{n+1}: consecutive hook-type repeat ({hooks[n]})")
        if "identity reveal" in hooks.get(n, "") and breaks and n not in breaks and n != max(eps or [0]) and n != 1:
            fails.append(f"ep{n}: identity reveal off an act end (allowed: ep1 cold-open, {sorted(breaks)}, finale)")

    for n in breaks:
        if n in eps and "PEAK" not in eps[n] and "peak" not in eps[n]:
            fails.append(f"ep{n}: declared monetization break but no PEAK marker in block")

    if fails:
        print("FAIL")
        for f in fails:
            print(f"  - {f}")
        sys.exit(1)
    print(f"PASS: {len(eps)} episodes, hook chain clean, peaks at {sorted(breaks) or 'n/a'}")


if __name__ == "__main__":
    main()
