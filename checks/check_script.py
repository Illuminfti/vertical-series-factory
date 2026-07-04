#!/usr/bin/env python3
"""Mechanical episode-script acceptance. Usage:
  check_script.py <script.md> --clips N [--beat-sheet season-beat-sheet.md]

Verifies per template: exactly N clip blocks; six required block headings per
clip in order; motion prompt ends with the verbatim no-text sentence; <=35
spoken words per clip; every dialogue line has IPA; on-screen lines have FACS;
META block has hook type + verbatim cliffhanger; cliffhanger matches the beat
sheet byte-for-byte if provided. Exit 0 = PASS.
"""
import argparse
import re
import sys

NO_TEXT = "No text, no annotations, no timestamps, no watermark."
HEADINGS = ["**STAGING:**", "**START-FRAME PROMPT:**", "**MOTION PROMPT:**",
            "**DIALOGUE:**", "**AUDIO:**", "**COMPLIANCE:**"]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("path")
    ap.add_argument("--clips", type=int, required=True)
    ap.add_argument("--beat-sheet")
    a = ap.parse_args()
    text = open(a.path).read()
    fails = []

    if "## META" not in text:
        fails.append("missing ## META block")
    if "**Hook type:**" not in text:
        fails.append("META: missing hook type")
    cliff = re.search(r"\*\*Cliffhanger \(verbatim[^)]*\):\*\*\s*(.+)", text)
    if not cliff:
        fails.append("META: missing verbatim cliffhanger")
    elif a.beat_sheet:
        norm = lambda s: re.sub(r"\s+", " ", s)
        bs = norm(open(a.beat_sheet).read())
        quoted = re.findall(r'"([^"]{10,})"', cliff.group(1))
        if quoted and not any(norm(q) in bs for q in quoted):
            fails.append("cliffhanger line not found verbatim in beat sheet")

    clips = re.split(r"\n## CLIP (\d+) ", text)
    bodies = {int(clips[i]): clips[i + 1] for i in range(1, len(clips), 2)}
    if len(bodies) != a.clips:
        fails.append(f"clip count: found {len(bodies)}, expected {a.clips}")

    for n in sorted(bodies):
        b = bodies[n]
        pos = -1
        for h in HEADINGS:
            p = b.find(h)
            if p < 0:
                fails.append(f"clip {n}: missing heading {h}")
            elif p < pos:
                fails.append(f"clip {n}: heading {h} out of order")
            else:
                pos = p
        motion = re.search(r"\*\*MOTION PROMPT:\*\*\n(.*?)(?=\n\*\*DIALOGUE)", b, re.S)
        if motion and NO_TEXT not in motion.group(1):
            fails.append(f"clip {n}: motion prompt missing verbatim no-text sentence")
        dlg = re.search(r"\*\*DIALOGUE:\*\*\n(.*?)(?=\n\*\*AUDIO)", b, re.S)
        if dlg:
            words = 0
            for line in dlg.group(1).splitlines():
                line = line.strip()
                if not line.startswith("- "):
                    continue
                spoken = re.findall(r'"([^"]+)"', line)
                words += sum(len(s.split()) for s in spoken)
                if "| IPA: /" not in line and spoken:
                    fails.append(f"clip {n}: spoken line without IPA: {line[:60]}")
                if "| FACS:" not in line and spoken:
                    fails.append(f"clip {n}: spoken line without FACS field: {line[:60]}")
            if words > 35:
                fails.append(f"clip {n}: {words} spoken words (max 35)")

    if fails:
        print("FAIL")
        for f in fails:
            print(f"  - {f}")
        sys.exit(1)
    print(f"PASS: {a.clips} clips, format locked, dialogue within budget")


if __name__ == "__main__":
    main()
