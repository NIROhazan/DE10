# -*- coding: utf-8 -*-
# Week 10 instructor guide in the DE10 texts (2026-12-18). Instructor only.
#   py mk_guide_w10.py [student ID]   -> explain_tpl_w10.json (TEACH / EXPLAIN / SLIDES of the template questions, from
#   their screens: the objective and each step's hint) and instructor_guide/guide.html
import json, os, re, shutil, sys
sys.path.insert(0, "C:/DE10/solutions/de10")
HERE = os.path.dirname(os.path.abspath(__file__)).replace("\\", "/")
import port
from load import load
G, W = load(10)
port.G = G
OBJ = json.load(open(f"{HERE}/objectives_w10.json", encoding="utf-8"))
sl = json.load(open("C:/DE10/solutions/de10/slides.json", encoding="utf-8"))["10"]["q"]
out = {"TEACH": {}, "EXPLAIN": {}, "SLIDES": {}}
for q in W:
    if not getattr(q, "tpl", False):
        continue
    out["TEACH"][q.name] = OBJ.get(q.name) or q.title
    ex = []
    for lines, _ in q.steps:
        h = lines[lines.index("@H") + 1:] if "@H" in lines else []
        ex.append(" ".join(re.sub(r"^רמז:\s*", "", l) for l in h) or "חישוב לפי הנוסחה שבמסך.")
    out["EXPLAIN"][q.name] = ex
    out["SLIDES"][q.name] = sl.get(q.id, "")
json.dump(out, open(f"{HERE}/explain_tpl_w10.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
# the guide, with the screens as the DE10 shows them
for q in W:
    led, page, psw, off = port.layout(q)
    port.fix_texts(q, off, psw)
    port.restyle(q, 10)
    port.slides(q, 10)
G.REPO = "C:/DE10/week10"
G.EXPLAIN_FILE = f"{HERE}/explain_w10.py"
sid = sys.argv[1] if len(sys.argv) > 1 else "316009489"
G.write(f"{HERE}/instructor_guide/guide.html", G.answers_guide(sid))
G.write(f"{HERE}/QUESTIONS_ANSWERS.md", G.questions_md(sid))
print("guide:", f"{HERE}/instructor_guide/guide.html")
