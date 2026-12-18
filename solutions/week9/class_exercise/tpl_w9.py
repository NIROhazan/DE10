# -*- coding: utf-8 -*-
# Week 9 in the lecturer's template (2026-12-15). Instructor only.
# The data are on HEX5 HEX4 HEX3, the student computes one output per step, puts it on the answer switches (from SW0 up)
# and presses KEY0; a right answer stays on HEX2..HEX0 (port.py, q.tpl / q.reveal). The LEDs show nothing in a compute
# question; in an investigate question they are data that the student reasons from, never the answer to copy.
# tq() builds one question; the parts tpl_w9_*.py define the questions, gen_w9.py swaps them in by name.
import random, sys
sys.path.insert(0, "C:/DE10/solutions")
import wk_common as C
from wk_common import hexd

HEXDIG = "A = 10     b = 11     C = 12     d = 13     E = 14     F = 15"	# the hex digits as the board shows them
UPONE = "מתג למעלה הוא 1, מתג למטה הוא 0."

def tq(name, title, variants, steps, describe, B, data=None, n=0, reveal=None, inputs=None, leds=None, nleds=0,
       echo=None, bystep=False, small=False):
    """One template question.
    data(p, k, x) -> [HEX5, HEX4, HEX3][:n] (numbers 0..15); k = the step (1..), x = the input switches as a number
    (MSB = inputs[0]); n = how many data digits (from HEX5 down).
    leds(p, k, x) -> [LEDR0, LEDR1, ...] (nleds bits): data of an investigate question.
    echo = {DE10 digit 5/4/3: [switches, MSB first]}: the input switches shown as a hex digit.
    reveal = {step: ([DE10 digits 2..0, MSB first], lowest switch, width, "hex" | "dec")}.
    bystep: the data change with the step (the step is part of the table row).
    steps = [(screen lines, answer(q, p) -> (want, mask))]."""
    inputs = inputs or [9]
    ni, ns = len(inputs), len(steps) + 1
    stb = (ns - 1).bit_length() if bystep else 0
    hexes = [None] * 4				# the core's HEX3..HEX0 = the DE10's HEX5..HEX2
    for d, sws in (echo or {}).items():
        assert 5 - d >= n, f"{name}: HEX{d} is both an echo and a data digit"
        hexes[5 - d] = list(sws)
    outs = [o for d in range(n) for o in hexd(3 - d)] + [("R", i) for i in range(nleds)]
    def tables(p):
        cols = [[] for _ in outs]
        for r in range(1 << (stb + ni)):
            k = min(max(r >> ni, 1), ns - 1) if stb else 1
            x = r & ((1 << ni) - 1)
            vals = []
            if n:
                dv = data(p, k, x)
                for d in range(n):
                    vals += [(dv[d] >> b) & 1 for b in range(4)]
            if nleds:
                vals += list(leds(p, k, x))
            for j, v in enumerate(vals):
                cols[j].append(v)
        return cols
    q = C.Q(id=name, name=name, title=title, inputs=inputs, flat=True, outs=outs, hexes=hexes, variants=variants,
            tables=tables, answer=lambda p: steps[-1][1](None, p), describe=describe, B=list(B), L=[], F=[],
            steps=list(steps), tpl=True, reveal=dict(reveal or {}), stb=stb, small=small or bool(stb and ni > 2))
    return q

def balanced(cands, key, k, seed):
    """Up to k variants from cands, as even as possible over key(p) (so the answer is not the same for most students)."""
    rng, groups = random.Random(seed), {}
    for p in cands:
        groups.setdefault(key(p), []).append(p)
    for g in groups.values():
        rng.shuffle(g)
    out, i = [], 0
    while len(out) < k and any(i < len(g) for g in groups.values()):
        for g in groups.values():
            if i < len(g) and len(out) < k:
                out.append(g[i])
        i += 1
    rng.shuffle(out)
    return out

# ================================================================ the pilot: Q03, Q16, Q20
QS = []

# Q03, slide 8: a 4-bit ripple-carry adder; A, B, Cin on the display; S, then Cout
VR4 = balanced([(a, b, c) for a in range(16) for b in range(16) for c in range(2)], lambda p: (p[0] + p[1] + p[2]) >> 4, 200, 81)
QS.append(tq("RIPPLE4", "שרשרת האדווה מהשקף", VR4, n=3, data=lambda p, k, x: list(p),
    reveal={1: ([0], 0, 4, "hex"), 2: ([1], 4, 1, "hex")},
    describe=lambda p: f"{p[0]} + {p[1]} + {p[2]} = {sum(p)}",
    B=["display:   HEX5 = A     HEX4 = B     HEX3 = Cin", "answer:   S = SW3..SW0, then Cout = SW4",
       "after a right answer:   HEX0 = S     HEX1 = Cout", "no input switches, the LEDs are off"],
    steps=[(["@G", "נתון מחבר אדווה (ריפל קארי אדר) של 4 ביטים: שרשרת של 4 מחברים מלאים (פול אדר).",
             "כל מחבר מלא עובד לפי הנוסחאות:", "S = A ^ B ^ Cin", "Cout = AB + ACin + BCin",
             "בתצוגה הכניסות למעגל. שני מספרים של 4 ביטים בבסיס 16 (הקסדצימלי), ונשא כניסה (קארי אין) של ביט אחד:",
             "HEX5 = A     HEX4 = B     HEX3 = Cin", "הספרות בתצוגה בבסיס 16:", HEXDIG,
             "@Q", "חשבו את הסכום (סאם) של המעגל, 4 ביטים:", "S = S3 S2 S1 S0",
             "@A", "שימו את התוצאה בבינארי במתגים:", "SW3 SW2 SW1 SW0 = S3 S2 S1 S0", UPONE, "לחצו לבדיקה על הכפתור:", "KEY0",
             "אחרי תשובה נכונה תראו את הסכום שחישבתם ב-", "HEX0 = S",
             "@H", "רמז: כתבו את שני המספרים בבינארי, וחברו עמודה אחרי עמודה מימין. נשא הכניסה (קארי אין) נכנס לעמודה הימנית."],
            lambda q, p: (sum(p) & 15, 0xF)),
           (["@G", "נתון אותו מחבר אדווה (ריפל קארי אדר), עם אותן כניסות:", "HEX5 = A     HEX4 = B     HEX3 = Cin",
             "הספרות בתצוגה בבסיס 16:", HEXDIG, "הסכום (סאם) שחישבתם מוצג ב-", "HEX0 = S",
             "@Q", "חשבו את נשא היציאה (קארי אאוט) של המחבר המלא (פול אדר) האחרון, השמאלי:", "Cout = ?",
             "@A", "שימו את התוצאה במתג:", "SW4 = Cout", UPONE, "לחצו לבדיקה על הכפתור:", "KEY0",
             "אחרי תשובה נכונה תראו את הנשא שחישבתם ב-", "HEX1 = Cout",
             "@H", "רמז: יש נשא יציאה (קארי אאוט) כשהסכום המלא, לפני שחותכים אותו ל-4 ביטים, הוא 16 או יותר:", "A + B + Cin >= 16"],
            lambda q, p: ((sum(p) >> 4) << 4, 0x10))]))

# Q16, slide 12: P of every column, B hidden; A on the input switches, only the P lamps; then G of the slide's A = 1011
QS.append(tq("GPCOLUMNS", "מעביר ומייצר של כל עמודה מהשקף", list(range(16)), inputs=[9, 8, 7, 6], echo={5: [9, 8, 7, 6]},
    nleds=4, leds=lambda b, k, a: [((a | b) >> i) & 1 for i in range(4)],
    reveal={1: ([0], 0, 4, "hex"), 2: ([1], 0, 4, "hex")}, describe=lambda b: f"B = {b:04b}",
    B=["switches:   A = SW9..SW6 (HEX5)", "lamps:   P3..P0 = LEDR3..LEDR0", "answer:   SW3..SW0",
       "after a right answer:   HEX0 = B     HEX1 = G3..G0"],
    steps=[(["@G", "נתונים אותות מעביר (פרופגייט) ומייצר (ג'נרייט) לכל עמודה:", "Pi = Ai + Bi", "Gi = Ai Bi",
             "בלוח המעגל של 4 עמודות.", "המספר הראשון על מתגי הכניסה, והמספר השני מוסתר:", "A = SW9 SW8 SW7 SW6", "HEX5 = A",
             "הנורות מראות רק את אותות המעביר:", "P3 P2 P1 P0 = LEDR3 LEDR2 LEDR1 LEDR0", "הספרות בתצוגה בבסיס 16:", HEXDIG,
             "@Q", "בחרו ערך למספר הראשון, כך שהנורות יגלו לכם את המספר המוסתר.", "מה המספר המוסתר?",
             "@A", "שימו אותו על מתגי התשובה:", "SW3 SW2 SW1 SW0 = B", UPONE, "לחצו לבדיקה על הכפתור:", "KEY0",
             "אחרי תשובה נכונה תראו בתצוגה את מה שמצאתם:", "HEX0 = B",
             "@H", "רמז: באיזה מצב המעביר (פרופגייט) של עמודה שווה בדיוק לביט של המספר המוסתר?", "Pi = Ai + Bi"],
            lambda q, b: (b, 0xF)),
           (["@G", "אותו מספר מוסתר. הוא מוצג עכשיו בתצוגה:", "HEX0 = B", "המספר הראשון הוא עכשיו הדוגמה מהשקף:", "A = 1011",
             "אות המייצר (ג'נרייט) של כל עמודה:", "Gi = Ai Bi", "אין נורות של המייצר.",
             "@Q", "חשבו את אותות המייצר של 4 העמודות.",
             "@A", "שימו אותם על מתגי התשובה, במקום התשובה הקודמת:", "SW3 SW2 SW1 SW0 = G3 G2 G1 G0", UPONE,
             "לחצו לבדיקה על הכפתור:", "KEY0", "אחרי תשובה נכונה תראו בתצוגה את מה שחישבתם:", "HEX1 = G3 G2 G1 G0",
             "@H", "רמז: כתבו את המספר המוסתר מתחת למספר של השקף, וחשבו כל עמודה לבד.", "מייצר (ג'נרייט) יוצא 1 רק כששני הביטים בעמודה 1."],
            lambda q, b: (b & 11, 0xF))]))

# Q20, slides 13-17: the carry out of a 4-bit block, with Cin = 0 (step 1) and Cin = 1 (step 2); HEX3 = the step's Cin
def blk(a, b):
    g, p = a & b, a | b
    G_ = 0
    for i in range(4):
        G_ = ((g >> i) & 1) | (((p >> i) & 1) & G_)
    return G_, int(p == 15)
def c3b(p, cin):
    G_, P_ = blk(*p)
    return G_ | (P_ & cin)
_ab = [(a, b) for a in range(16) for b in range(16)]
VBC = balanced(_ab, lambda p: (c3b(p, 0), c3b(p, 1)), 120, 92)	# a third: kill, a third: propagate (0 then 1), a third: generate
QS.append(tq("BLOCKCIN", "הנשא שיוצא מהבלוק", VBC, n=3, bystep=True, data=lambda p, k, x: [p[0], p[1], k - 1],
    reveal={1: ([0], 0, 1, "hex"), 2: ([1], 1, 1, "hex")}, describe=lambda p: f"A {p[0]:X} B {p[1]:X}: C3 {c3b(p, 0)} {c3b(p, 1)}",
    B=["display:   HEX5 = A     HEX4 = B     HEX3 = Cin (0 in step 1, 1 in step 2)", "answer:   SW0, then SW1",
       "after a right answer:   HEX0 = C3 (Cin = 0)     HEX1 = C3 (Cin = 1)", "no input switches, the LEDs are off"],
    steps=[(["@G", "נתון בלוק של 4 ביטים של מחבר הצצה קדימה (קארי לוקאהד אדר).", "הנשא (קארי) שיוצא מהבלוק:",
             "C3 = G3:0 + P3:0 Cin", "G3:0 = G3 + P3 (G2 + P2 (G1 + P1 G0))", "P3:0 = P3 P2 P1 P0",
             "בתצוגה שני המספרים שנכנסים לבלוק, ונשא הכניסה (קארי אין):", "HEX5 = A     HEX4 = B     HEX3 = Cin = 0",
             "הספרות בתצוגה בבסיס 16:", HEXDIG,
             "@Q", "חשבו את הנשא שיוצא מהבלוק.",
             "@A", "שימו אותו על מתג התשובה:", "SW0 = C3", UPONE, "לחצו לבדיקה על הכפתור:", "KEY0",
             "אחרי תשובה נכונה תראו בתצוגה את מה שחישבתם:", "HEX0 = C3",
             "@H", "רמז: חשבו קודם את המייצר (ג'נרייט) ואת המעביר (פרופגייט) של כל עמודה:", "Gi = Ai Bi     Pi = Ai + Bi"],
            lambda q, p: (c3b(p, 0), 0x1)),
           (["@G", "אותם שני מספרים. עכשיו נשא הכניסה (קארי אין) הוא 1:", "HEX3 = Cin = 1", "C3 = G3:0 + P3:0 Cin",
             "הספרות בתצוגה בבסיס 16:", HEXDIG,
             "@Q", "חשבו שוב את הנשא (קארי) שיוצא מהבלוק.",
             "@A", "שימו אותו על מתג התשובה הבא:", "SW1 = C3", UPONE, "לחצו לבדיקה על הכפתור:", "KEY0",
             "אחרי תשובה נכונה תראו בתצוגה את מה שחישבתם:", "HEX1 = C3",
             "@H", "רמז: נשא הכניסה עובר דרך הבלוק רק אם הבלוק מעביר (פרופגייט) נשא."],
            lambda q, p: (c3b(p, 1) << 1, 0x2))]))
