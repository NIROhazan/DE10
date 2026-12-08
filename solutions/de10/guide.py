# -*- coding: utf-8 -*-
# The instructor's guide of one week, for the DE10-Lite: the DE1 generator's guide (G.answers_guide), but built from the
# questions after the same changes port.py makes - LEDG -> LEDR, the moved LEDs / page switch, and the approved
# restyle texts (restyle/wN.json) - so the guide shows the screens the students see now. Instructor only.
#   py guide.py 4 [--answers <ID>]    -> C:/DE10/solutions/week4/class_exercise/instructor_guide/guide.html
import argparse, re, sys
import port
from load import load

ap = argparse.ArgumentParser()
ap.add_argument("week", type=int)
ap.add_argument("--answers", default="316009489")
a = ap.parse_args()
G, W = load(a.week)
port.G = G
moved = []
for q in W:
    led, page, psw, off = port.layout(q)
    if off or page: moved.append(q.id)
    port.fix_texts(q, off, psw)
    port.restyle(q, a.week)
    port.slides(q, a.week)
G.REPO = f"C:/DE10/week{a.week}"			# the DE10 lesson.txt
base = "C:/DE10/solutions/class_exercise" if a.week == 3 else f"C:/DE10/solutions/week{a.week}/class_exercise"
html = G.answers_guide(a.answers)
html = html.replace("נוצר אוטומטית מ-", "נוצר אוטומטית (DE10-Lite, הטקסטים של היום) מ-")
# 2026-12-08: the 3-block screen marks (@G/@Q/@A/@H, see tools/run.ps1) as small labels instead of raw code lines
LBL = {"G": "נתון", "Q": "שאלה", "A": "תשובה", "H": "רמז"}
html = re.sub(r'<code dir="ltr">@([GQAH])</code>', lambda m: f'<b style="color:#36c">{LBL[m.group(1)]}:</b>', html)
# the "what is hidden" notes come from the DE1 names; with no moved LEDs / page switch in the week, LEDGi is LEDRi
if not moved: html = re.sub(r"LEDG(\d)", r"LEDR", html)
left = sorted(set(re.findall(r"LEDG\d", html)))
G.write(f"{base}/instructor_guide/guide.html", html)
print(f"week {a.week}: {base}/instructor_guide/guide.html  ({len(W)} questions)" + (f"  WARNING: still names {left}" if left else ""))
