# -*- coding: utf-8 -*-
# Week 9 in the lecturer's template, part b (2026-12-15): Q18, Q19, Q21..Q31. Instructor only.
# Same style as the pilots in tpl_w9.py; gen_w9.py swaps these in by name (so no import of gen_w9 here: circular).
import itertools, random, sys
sys.path.insert(0, "C:/DE10/solutions")
from wk_common import rv
from tpl_w9 import tq, balanced, HEXDIG, UPONE

KEY = ["לחצו לבדיקה על הכפתור:", "KEY0"]
PERM4 = list(itertools.permutations(range(4)))
_ab = [(a, b) for a in range(16) for b in range(16)]

def cell(black, r):				# r = G_hi P_hi G_lo P_lo (SW9..SW6); -> G, P of the cell (P = 0 in a gray cell)
    gh, ph, gl_, pl = (r >> 3) & 1, (r >> 2) & 1, (r >> 1) & 1, r & 1
    return gh | (ph & gl_), (ph & pl) if black else 0
def carries(a, b, c=0):				# the carry out of every column of a + b + c
    return sum((((a & ((2 << i) - 1)) + (b & ((2 << i) - 1)) + c) >> (i + 1) & 1) << i for i in range(4))
def blockgp(a, b):
    g, p = a & b, a | b
    G_ = 0
    for i in range(4):
        G_ = ((g >> i) & 1) | (((p >> i) & 1) & G_)
    return G_, int(p == 15)
def gpspan(a, b, hi, lo):			# G and P of the block hi:lo
    G_, P_ = 0, 1
    for i in range(lo, hi + 1):
        g, p_ = (a >> i) & (b >> i) & 1, ((a | b) >> i) & 1
        G_ = g | (p_ & G_)
        P_ &= p_
    return G_, P_
def gp2(a, b, hi, lo):				# G P of the block as a 2-bit number (SW1 = G, SW0 = P)
    g, p_ = gpspan(a, b, hi, lo)
    return (g << 1) | p_

QS = []

# Q18, slide 30: one black cell; step 1 its G from the three G inputs, step 2 its P from the two P inputs
QS.append(tq("BLACKCELL", "התא השחור מהשקף", list(itertools.product(range(2), repeat=4)), n=3, bystep=True,
    data=lambda p, k, x: [p[0], p[1], p[2]] if k == 1 else [p[1], p[3], 0],
    reveal={1: ([0], 0, 1, "hex"), 2: ([1], 1, 1, "hex")},
    describe=lambda p: "G_i:k P_i:k G_k-1:j P_k-1:j = " + "".join(map(str, p)),
    B=["display:   step 1: HEX5 = G_i:k     HEX4 = P_i:k     HEX3 = G_k-1:j", "   step 2: HEX5 = P_i:k     HEX4 = P_k-1:j     HEX3 = 0",
       "answer:   SW0 = G_i:j, then SW1 = P_i:j", "after a right answer:   HEX0 = G_i:j     HEX1 = P_i:j", "no input switches, the LEDs are off"],
    steps=[(["@G", "נתון תא שחור (בלאק סל) של מחבר תחיליות (פריפיקס אדר).", "הוא מחבר בלוק שמאלי ובלוק ימני לבלוק אחד:",
             "G_i:j = G_i:k + P_i:k G_k-1:j", "בתצוגה הכניסות של התא:", "HEX5 = G_i:k     HEX4 = P_i:k     HEX3 = G_k-1:j",
             "@Q", "חשבו את המייצר (ג'נרייט) שיוצא מהתא.",
             "@A", "שימו אותו על מתג התשובה:", "SW0 = G_i:j", UPONE] + KEY +
            ["אחרי תשובה נכונה תראו בתצוגה את מה שחישבתם:", "HEX0 = G_i:j",
             "@H", "רמז: התא מייצר נשא (קארי) אם הבלוק השמאלי מייצר, או אם הבלוק השמאלי מעביר (פרופגייט) נשא שהבלוק הימני מייצר."],
            lambda q, p: (p[0] | (p[1] & p[2]), 0x1)),
           (["@G", "אותו תא שחור (בלאק סל). עכשיו בתצוגה כניסות המעביר (פרופגייט):",
             "HEX5 = P_i:k     HEX4 = P_k-1:j     HEX3 = 0 (not used)", "P_i:j = P_i:k P_k-1:j",
             "@Q", "חשבו את המעביר שיוצא מהתא.",
             "@A", "שימו אותו על מתג התשובה הבא:", "SW1 = P_i:j", UPONE] + KEY +
            ["אחרי תשובה נכונה תראו בתצוגה את מה שחישבתם:", "HEX1 = P_i:j",
             "@H", "רמז: התא מעביר נשא (קארי) רק אם שני הבלוקים מעבירים."],
            lambda q, p: ((p[1] & p[3]) << 1, 0x2))]))

# Q19, slide 11: one column's G, P and carry out, one bit per step; the row Ai Bi C(i-1) on the display
def gpc(p):
    a, b, c = p
    g, p_ = a & b, a | b
    return g, p_, g | (p_ & c)
QS.append(tq("GPROW", "מייצר ומעביר של עמודה מהשקף", list(itertools.product(range(2), repeat=3)), n=3, data=lambda p, k, x: list(p),
    reveal={1: ([0], 0, 1, "hex"), 2: ([1], 1, 1, "hex"), 3: ([2], 2, 1, "hex")},
    describe=lambda p: f"Ai Bi C(i-1) = {p[0]}{p[1]}{p[2]}: Gi Pi Ci = " + "".join(map(str, gpc(p))),
    B=["display:   HEX5 = Ai     HEX4 = Bi     HEX3 = C(i-1)", "answer:   SW0 = Gi, then SW1 = Pi, then SW2 = Ci",
       "after a right answer:   HEX0 = Gi     HEX1 = Pi     HEX2 = Ci", "no input switches, the LEDs are off"],
    steps=[(["@G", "בתצוגה עמודה אחת של מחבר (אדר): שני הביטים שלה, והנשא (קארי) שנכנס אליה:",
             "HEX5 = Ai     HEX4 = Bi     HEX3 = C(i-1)", "אות המייצר (ג'נרייט) של העמודה:", "Gi = Ai Bi",
             "@Q", "חשבו את המייצר של העמודה.",
             "@A", "שימו אותו על מתג התשובה:", "SW0 = Gi", UPONE] + KEY +
            ["אחרי תשובה נכונה תראו בתצוגה את מה שחישבתם:", "HEX0 = Gi",
             "@H", "רמז: מייצר (ג'נרייט) דולק רק כששני הביטים 1."],
            lambda q, p: (gpc(p)[0], 0x1)),
           (["@G", "אותה עמודה. אות המעביר (פרופגייט) שלה:", "Pi = Ai + Bi",
             "@Q", "חשבו את המעביר של העמודה.",
             "@A", "שימו אותו על מתג התשובה הבא:", "SW1 = Pi", UPONE] + KEY +
            ["אחרי תשובה נכונה תראו בתצוגה את מה שחישבתם:", "HEX1 = Pi",
             "@H", "רמז: מעביר (פרופגייט) דולק כשלפחות ביט אחד 1."],
            lambda q, p: (gpc(p)[1] << 1, 0x2)),
           (["@G", "אותה עמודה. הנשא (קארי) שיוצא ממנה:", "Ci = Gi + Pi C(i-1)",
             "המייצר (ג'נרייט) והמעביר (פרופגייט) שחישבתם מוצגים בתצוגה:", "HEX0 = Gi     HEX1 = Pi",
             "@Q", "חשבו את הנשא שיוצא מהעמודה.",
             "@A", "שימו אותו על מתג התשובה הבא:", "SW2 = Ci", UPONE] + KEY +
            ["אחרי תשובה נכונה תראו בתצוגה את מה שחישבתם:", "HEX2 = Ci",
             "@H", "רמז: יוצא נשא (קארי) כשהעמודה מייצרת, או כשהיא מעבירה ונכנס אליה נשא."],
            lambda q, p: (gpc(p)[2] << 2, 0x4))]))

# Q21, slides 19 and 25: the carry chain of two 4-bit CLA blocks; step 1 block 1 with Cin, step 2 block 2 with C3
def chain(p):
    g0, p0, g1, p1, c = p
    c3 = g0 | (p0 & c)
    return c3, g1 | (p1 & c3)
QS.append(tq("CLACHAIN", "שרשרת הבלוקים מהשקף", list(itertools.product(range(2), repeat=5)), n=3, bystep=True,
    data=lambda p, k, x: [p[0], p[1], p[4]] if k == 1 else [p[2], p[3], chain(p)[0]],
    reveal={1: ([0], 0, 1, "hex"), 2: ([1], 1, 1, "hex")},
    describe=lambda p: "G3:0 P3:0 G7:4 P7:4 Cin = " + "".join(map(str, p)) + f": C3 C7 = {chain(p)[0]}{chain(p)[1]}",
    B=["display:   step 1: HEX5 = G3:0     HEX4 = P3:0     HEX3 = Cin", "   step 2: HEX5 = G7:4     HEX4 = P7:4     HEX3 = C3",
       "answer:   SW0 = C3, then SW1 = C7", "after a right answer:   HEX0 = C3     HEX1 = C7", "no input switches, the LEDs are off"],
    steps=[(["@G", "נתון מחבר הצצה קדימה (קארי לוקאהד אדר) עם בלוקים של 4 ביטים.", "הנשא (קארי) שיוצא מהבלוק הראשון:",
             "C3 = G3:0 + P3:0 Cin", "בתצוגה המייצר (ג'נרייט) והמעביר (פרופגייט) של הבלוק הראשון, ונשא הכניסה (קארי אין):",
             "HEX5 = G3:0     HEX4 = P3:0     HEX3 = Cin",
             "@Q", "חשבו את הנשא שיוצא מהבלוק הראשון.",
             "@A", "שימו אותו על מתג התשובה:", "SW0 = C3", UPONE] + KEY +
            ["אחרי תשובה נכונה תראו בתצוגה את מה שחישבתם:", "HEX0 = C3",
             "@H", "רמז: יוצא נשא (קארי) אם הבלוק מייצר (ג'נרייט), או אם הוא מעביר (פרופגייט) ונכנס אליו נשא."],
            lambda q, p: (chain(p)[0], 0x1)),
           (["@G", "הנשא (קארי) שיצא מהבלוק הראשון נכנס לבלוק השני. הוא מוצג בתצוגה:", "HEX0 = C3",
             "עכשיו בתצוגה המייצר (ג'נרייט) והמעביר (פרופגייט) של הבלוק השני, והנשא שנכנס אליו:",
             "HEX5 = G7:4     HEX4 = P7:4     HEX3 = C3", "C7 = G7:4 + P7:4 C3",
             "@Q", "חשבו את הנשא שיוצא מהבלוק השני.",
             "@A", "שימו אותו על מתג התשובה הבא:", "SW1 = C7", UPONE] + KEY +
            ["אחרי תשובה נכונה תראו בתצוגה את מה שחישבתם:", "HEX1 = C7",
             "@H", "רמז: זו אותה נוסחה כמו בשלב הקודם. נשא הכניסה (קארי אין) הוחלף בנשא שיצא מהבלוק הראשון."],
            lambda q, p: (chain(p)[1] << 1, 0x2))]))

# Q22, slides 28-29: in the prefix adder Cin is column -1 (G_-1), C_i = G_i:-1; step 1 the carries, step 2 the sum
VPC = balanced(_ab, lambda p: carries(p[0], p[1], 1), 200, 88)
QS.append(tq("PREFIXCIN", "נשא הכניסה של מחבר התחיליות", VPC, n=3, data=lambda p, k, x: [p[0], p[1], 1],
    reveal={1: ([0], 0, 4, "hex"), 2: ([1], 0, 4, "hex")},
    describe=lambda p: f"{p[0]} + {p[1]} + 1: G_i:-1 {carries(p[0], p[1], 1):04b}, S {(p[0] + p[1] + 1) & 15}",
    B=["display:   HEX5 = A     HEX4 = B     HEX3 = Cin = 1", "answer:   SW3..SW0 = C3..C0, then SW3..SW0 = S",
       "after a right answer:   HEX0 = C3..C0     HEX1 = S", "no input switches, the LEDs are off"],
    steps=[(["@G", "נתון מחבר תחיליות (פריפיקס אדר).", "עמודה מינוס 1 מחזיקה את נשא הכניסה (קארי אין).",
             "הנשא (קארי) שיוצא מכל עמודה הוא המייצר (ג'נרייט) של הבלוק מהעמודה הזו עד עמודה מינוס 1:",
             "G_-1 = Cin     C_i = G_i:-1", "בתצוגה שני המספרים ונשא הכניסה:", "HEX5 = A     HEX4 = B     HEX3 = Cin = 1",
             "הספרות בתצוגה בבסיס 16:", HEXDIG,
             "@Q", "חשבו את הנשא שיוצא מכל אחת מ-4 העמודות.",
             "@A", "שימו את הנשאים על מתגי התשובה, כל עמודה על המתג שלה:", "SW3 SW2 SW1 SW0 = G_3:-1 G_2:-1 G_1:-1 G_0:-1", UPONE] + KEY +
            ["אחרי תשובה נכונה תראו בתצוגה את מה שחישבתם:", "HEX0 = C3 C2 C1 C0",
             "@H", "רמז: חברו ביד את שני המספרים ועוד 1, ובדקו מאילו עמודות יוצא נשא (קארי)."],
            lambda q, p: (carries(p[0], p[1], 1), 0xF)),
           (["@G", "אותם נתונים, והנשאים שמצאתם:", "HEX5 = A     HEX4 = B     HEX3 = Cin = 1     HEX0 = C3 C2 C1 C0",
             "כל ביט של הסכום (סאם) משתמש בנשא (קארי) שנכנס לעמודה שלו. לעמודה 0 נכנס הנשא של עמודה מינוס 1:",
             "Si = Ai ^ Bi ^ C(i-1)     C(-1) = G_-1 = Cin",
             "@Q", "חשבו את הסכום, 4 ביטים בלי נשא היציאה (קארי אאוט).",
             "@A", "שימו את הסכום על מתגי התשובה, במקום התשובה הקודמת:", "SW3 SW2 SW1 SW0 = S3 S2 S1 S0", UPONE] + KEY +
            ["אחרי תשובה נכונה תראו בתצוגה את מה שחישבתם:", "HEX1 = S",
             "@H", "רמז: בכל עמודה, הוסיפו לשני הביטים את הנשא שיוצא מהעמודה שמימינה (הנשאים שמצאתם בשלב הקודם)."],
            lambda q, p: ((p[0] + p[1] + 1) & 15, 0xF))]))

# Q23: one column, 4 lamps = G, P, kill (NOR), XOR in a hidden order; step 1 which lamp is G, step 2 which is P
GKF = [lambda a, b: a & b, lambda a, b: a | b, lambda a, b: 1 - (a | b), lambda a, b: a ^ b]	# G, P, kill, XOR
def ledsel(sw):					# the LED-number code on two answer switches
    return [f"LEDR{i} -> {sw} = {i:02b}" for i in range(4)]
QS.append(tq("GENKILL", "מייצר, מעביר או הורג", PERM4, inputs=[9, 8], echo={5: [9], 4: [8]}, nleds=4,
    leds=lambda p, k, x: [GKF[p[i]]((x >> 1) & 1, x & 1) for i in range(4)],
    reveal={1: ([0], 0, 2, "hex"), 2: ([1], 2, 2, "hex")},
    describe=lambda p: " ".join(f"LEDR{i}={['G', 'P', 'K', 'XOR'][p[i]]}" for i in range(4)),
    B=["switches:   Ai = SW9 (HEX5)     Bi = SW8 (HEX4)", "lamps:   LEDR3..LEDR0 = G, P, kill (NOR), XOR in a hidden order",
       "answer:   SW1 SW0 = the G lamp, then SW3 SW2 = the P lamp", "after a right answer:   HEX0 = G lamp     HEX1 = P lamp"],
    steps=[(["@G", "בלוח עמודה אחת של מחבר (אדר), וארבע נורות.", "כל נורה היא שער אחר של אותן שתי כניסות:",
             "Ai = SW9     Bi = SW8", "HEX5 = Ai     HEX4 = Bi", "LEDR3 LEDR2 LEDR1 LEDR0",
             "נורה אחת היא המייצר (ג'נרייט):", "Gi = Ai Bi", "נורה אחת היא המעביר (פרופגייט):", "Pi = Ai + Bi",
             "ושתי האחרות הן שערים אחרים, למשל ההורג (קיל).",
             "@Q", "נסו את כל ארבעת הצירופים של הכניסות.", "איזו נורה היא המייצר?",
             "@A", "שימו את המספר של הנורה בבינארי על מתגי התשובה:"] + ledsel("SW1 SW0") + [UPONE] + KEY +
            ["אחרי תשובה נכונה תראו בתצוגה את מה שמצאתם:", "HEX0 = LED number",
             "@H", "רמז: המייצר (ג'נרייט) דולק רק כששתי הכניסות 1. מצאו את הנורה שדולקת רק בצירוף הזה."],
            lambda q, p: (p.index(0), 0x3)),
           (["@G", "אותה עמודה ואותן ארבע נורות.", "אות המעביר (פרופגייט):", "Pi = Ai + Bi",
             "@Q", "איזו נורה היא המעביר?",
             "@A", "שימו את המספר של הנורה בבינארי על מתגי התשובה הבאים:"] + ledsel("SW3 SW2") + [UPONE] + KEY +
            ["אחרי תשובה נכונה תראו בתצוגה את מה שמצאתם:", "HEX1 = LED number",
             "@H", "רמז: המעביר (פרופגייט) דולק כשלפחות כניסה אחת 1, וגם כששתיהן 1.", "נורה שכבויה כששתי הכניסות 1 היא לא המעביר."],
            lambda q, p: (p.index(1) << 2, 0xC))]))

# Q24: G and P of 4 columns; A, B on the display; G on SW3..SW0, then P on SW7..SW4
VGP = balanced(_ab, lambda p: p[0] | p[1], 200, 91)
QS.append(tq("GENPROP", "אותות מייצר ומעביר", VGP, n=2, data=lambda p, k, x: list(p),
    reveal={1: ([0], 0, 4, "hex"), 2: ([1], 4, 4, "hex")},
    describe=lambda p: f"A {p[0]:04b} B {p[1]:04b}: G {p[0] & p[1]:04b} P {p[0] | p[1]:04b}",
    B=["display:   HEX5 = A     HEX4 = B", "answer:   SW3..SW0 = G3..G0, then SW7..SW4 = P3..P0",
       "after a right answer:   HEX0 = G     HEX1 = P", "no input switches, the LEDs are off"],
    steps=[(["@G", "בתצוגה שני מספרים של 4 ביטים:", "HEX5 = A     HEX4 = B", "הספרות בתצוגה בבסיס 16:", HEXDIG,
             "אות המייצר (ג'נרייט) של כל עמודה:", "Gi = Ai Bi",
             "@Q", "חשבו את המייצר של כל אחת מ-4 העמודות.",
             "@A", "שימו את המייצרים על מתגי התשובה, כל עמודה על המתג שלה:", "SW3 SW2 SW1 SW0 = G3 G2 G1 G0", UPONE] + KEY +
            ["אחרי תשובה נכונה תראו בתצוגה את מה שחישבתם:", "HEX0 = G3 G2 G1 G0",
             "@H", "רמז: כתבו כל ספרה בבינארי, אחת מעל השנייה, וחשבו כל עמודה לבד."],
            lambda q, p: (p[0] & p[1], 0xF)),
           (["@G", "אותם שני מספרים:", "HEX5 = A     HEX4 = B", "אות המעביר (פרופגייט) של כל עמודה:", "Pi = Ai + Bi",
             "הספרות בתצוגה בבסיס 16:", HEXDIG,
             "@Q", "חשבו את המעביר של כל אחת מ-4 העמודות.",
             "@A", "שימו את המעבירים על מתגי התשובה הבאים, כל עמודה על המתג שלה:", "SW7 SW6 SW5 SW4 = P3 P2 P1 P0", UPONE] + KEY +
            ["אחרי תשובה נכונה תראו בתצוגה את מה שחישבתם:", "HEX1 = P3 P2 P1 P0",
             "@H", "רמז: מעביר (פרופגייט) דולק כשלפחות אחד משני הביטים בעמודה 1."],
            lambda q, p: ((p[0] | p[1]) << 4, 0xF0))]))

# Q25: G and P of a 4-bit block; P on SW0, then G on SW1 (balanced: P = 1 in about half of the variants)
VBG = balanced(_ab, lambda p: blockgp(*p)[1], 160, 95)
QS.append(tq("BLOCKGP", "מייצר ומעביר של בלוק", VBG, n=2, data=lambda p, k, x: list(p),
    reveal={1: ([0], 0, 1, "hex"), 2: ([1], 1, 1, "hex")},
    describe=lambda p: f"A {p[0]:04b} B {p[1]:04b}: G3:0 {blockgp(*p)[0]} P3:0 {blockgp(*p)[1]}",
    B=["display:   HEX5 = A     HEX4 = B", "answer:   SW0 = P3:0, then SW1 = G3:0",
       "after a right answer:   HEX0 = P3:0     HEX1 = G3:0", "no input switches, the LEDs are off"],
    steps=[(["@G", "בתצוגה שני מספרים של 4 ביטים, שנכנסים לבלוק של 4 עמודות:", "HEX5 = A     HEX4 = B",
             "הספרות בתצוגה בבסיס 16:", HEXDIG, "הבלוק מעביר (פרופגייט) נשא (קארי) כשכל העמודות שלו מעבירות:", "P3:0 = P3 P2 P1 P0",
             "@Q", "חשבו את המעביר של הבלוק.",
             "@A", "שימו אותו על מתג התשובה:", "SW0 = P3:0", UPONE] + KEY +
            ["אחרי תשובה נכונה תראו בתצוגה את מה שחישבתם:", "HEX0 = P3:0",
             "@H", "רמז: חשבו קודם את המעביר של כל עמודה:", "Pi = Ai + Bi"],
            lambda q, p: (blockgp(*p)[1], 0x1)),
           (["@G", "אותם שני מספרים:", "HEX5 = A     HEX4 = B", "המייצר (ג'נרייט) של הבלוק:", "G3:0 = G3 + P3 (G2 + P2 (G1 + P1 G0))",
             "הספרות בתצוגה בבסיס 16:", HEXDIG,
             "@Q", "חשבו את המייצר של הבלוק.",
             "@A", "שימו אותו על מתג התשובה הבא:", "SW1 = G3:0", UPONE] + KEY +
            ["אחרי תשובה נכונה תראו בתצוגה את מה שחישבתם:", "HEX1 = G3:0",
             "@H", "רמז: חשבו קודם את המייצר ואת המעביר (פרופגייט) של כל עמודה:", "Gi = Ai Bi     Pi = Ai + Bi",
             "הבלוק מייצר נשא (קארי) אם יוצא נשא מהעמודה השמאלית, גם כשלא נכנס נשא מימין."],
            lambda q, p: (blockgp(*p)[0] << 1, 0x2))]))

# Q26: block G and P with a hidden B (1..14); A on SW9..SW6; LEDR0 = P3:0, LEDR1 = G3:0 are the data
QS.append(tq("BLOCKHIDDEN", "מייצר ומעביר של בלוק עם מספר מוסתר", list(range(1, 15)), inputs=[9, 8, 7, 6], echo={5: [9, 8, 7, 6]},
    nleds=2, leds=lambda b, k, a: [int((a | b) == 15), int(a + b >= 16)],
    reveal={1: ([0], 0, 4, "hex"), 2: ([1], 0, 4, "hex"), 3: ([2], 0, 4, "hex")}, describe=lambda b: f"B = {b:04b}",
    B=["switches:   A = SW9..SW6 (HEX5)", "lamps:   P3:0 = LEDR0     G3:0 = LEDR1", "answer:   SW3..SW0 in every step",
       "after a right answer:   HEX0 = the bits that must be 1     HEX1 = count     HEX2 = smallest A with G"],
    steps=[(["@G", "בלוח בלוק של 4 ביטים.", "המספר הראשון על מתגי הכניסה, והמספר השני מוסתר:", "A = SW9 SW8 SW7 SW6", "HEX5 = A",
             "הבלוק מעביר (פרופגייט) נשא (קארי) כשכל העמודות שלו מעבירות:", "P3:0 = P3 P2 P1 P0     Pi = Ai + Bi",
             "הנורות מראות את המעביר ואת המייצר (ג'נרייט) של הבלוק:", "P3:0 = LEDR0     G3:0 = LEDR1",
             "הספרות בתצוגה בבסיס 16:", HEXDIG,
             "@Q", "באילו ביטים המספר הראשון חייב להיות 1 כדי שהבלוק יעביר נשא?",
             "@A", "הרימו את מתגי התשובה של הביטים האלה:", "SW3 SW2 SW1 SW0 = A3 A2 A1 A0", UPONE] + KEY +
            ["אחרי תשובה נכונה תראו בתצוגה את מה שמצאתם:", "HEX0 = A3 A2 A1 A0",
             "@H", "רמז: הרימו את כל מתגי הכניסה, והורידו אחד בכל פעם. מתי כבתה נורת המעביר (פרופגייט)?"],
            lambda q, b: (~b & 15, 0xF)),
           (["@G", "אותו בלוק ואותו מספר מוסתר.", "הבלוק מעביר (פרופגייט) נשא (קארי) כשנורת המעביר דולקת:", "P3:0 = LEDR0",
             "הספרות בתצוגה בבסיס 16:", HEXDIG,
             "@Q", "לכמה ערכים שונים של המספר הראשון הבלוק מעביר נשא?",
             "@A", "שימו את המספר בבינארי על מתגי התשובה, במקום התשובה הקודמת:", "8 = SW3   4 = SW2   2 = SW1   1 = SW0", UPONE] + KEY +
            ["אחרי תשובה נכונה תראו בתצוגה את מה שמצאתם:", "HEX1 = count",
             "@H", "רמז: היעזרו בתשובה של השלב הקודם. הביטים שלא חייבים להיות 1 יכולים להיות 0 או 1."],
            lambda q, b: (1 << bin(b).count("1"), 0xF)),
           (["@G", "אותו בלוק ואותו מספר מוסתר.", "הבלוק מייצר (ג'נרייט) נשא (קארי) כשנורת המייצר דולקת:",
             "G3:0 = G3 + P3 (G2 + P2 (G1 + P1 G0))", "G3:0 = LEDR1", "הספרות בתצוגה בבסיס 16:", HEXDIG,
             "@Q", "מה הערך הקטן ביותר של המספר הראשון שבו הבלוק מייצר נשא?", "חשבו קודם, ורק אחר כך בדקו בנורה.",
             "@A", "שימו את המספר בבינארי על מתגי התשובה, במקום התשובה הקודמת:", "8 = SW3   4 = SW2   2 = SW1   1 = SW0", UPONE] + KEY +
            ["אחרי תשובה נכונה תראו בתצוגה את מה שמצאתם:", "HEX2 = A",
             "@H", "רמז: המספר המוסתר הוא ההפך של התשובה של השלב הראשון.",
             "הבלוק מייצר (ג'נרייט) נשא כשהסכום לא נכנס ב-4 ביטים:", "A + B >= 16"],
            lambda q, b: (16 - b, 0xF))]))

# Q27, slide 8: the carry out of every column, then the sum; A, B, Cin on the display
VABC = balanced([(a, b, c) for a in range(16) for b in range(16) for c in range(2)], lambda p: carries(*p), 200, 92)
QS.append(tq("CARRIES", "הנשאים של כל העמודות", VABC, n=3, data=lambda p, k, x: list(p),
    reveal={1: ([0], 0, 4, "hex"), 2: ([1], 0, 4, "hex")},
    describe=lambda p: f"{p[0]} + {p[1]} + {p[2]}: carries {carries(*p):04b}, S {sum(p) & 15}",
    B=["display:   HEX5 = A     HEX4 = B     HEX3 = Cin", "answer:   SW3..SW0 = C3..C0, then SW3..SW0 = S",
       "after a right answer:   HEX0 = C3..C0     HEX1 = S", "no input switches, the LEDs are off"],
    steps=[(["@G", "הספרות בתצוגה בבסיס 16:", HEXDIG, "נתונים שני מספרים של 4 ביטים ונשא כניסה (קארי אין):",
             "HEX5 = A     HEX4 = B     HEX3 = Cin",
             "עמודה 0 היא הימנית. כל עמודה מייצרת (ג'נרייט) נשא, או מעבירה (פרופגייט) את הנשא שנכנס אליה:",
             "Gi = Ai Bi     Pi = Ai + Bi", "Ci = Gi + Pi C(i-1)     C(-1) = Cin",
             "@Q", "חשבו את הנשא (קארי) שיוצא מכל אחת מארבע העמודות.",
             "@A", "שימו את הנשאים על מתגי התשובה, כל עמודה על המתג שלה:", "SW3 SW2 SW1 SW0 = C3 C2 C1 C0", UPONE] + KEY +
            ["אחרי תשובה נכונה יופיעו הנשאים, כספרה בבסיס 16:", "HEX0 = C3 C2 C1 C0",
             "@H", "רמז: כתבו את שני המספרים בבינארי זה מעל זה, וחברו ביד מימין לשמאל.", "הנשא (קארי) שנכנס לעמודה 0 הוא נשא הכניסה."],
            lambda q, p: (carries(*p), 0xF)),
           (["@G", "אותם נתונים, והנשאים שמצאתם:", "HEX5 = A     HEX4 = B     HEX3 = Cin     HEX0 = C3 C2 C1 C0",
             "@Q", "חשבו את הסכום (סאם), 4 ביטים בלי נשא היציאה (קארי אאוט).",
             "@A", "שימו את הסכום על מתגי התשובה:", "SW3 SW2 SW1 SW0 = S3 S2 S1 S0", UPONE] + KEY +
            ["אחרי תשובה נכונה יופיע הסכום:", "HEX1 = S",
             "@H", "רמז: כל ביט של הסכום משתמש בנשא (קארי) שנכנס לעמודה שלו:", "Si = Ai ^ Bi ^ C(i-1)"],
            lambda q, p: (sum(p) & 15, 0xF))]))

# Q28: one column's P is a hidden gate (OR and XOR are right, AND is wrong); B on HEX5, A on SW9..SW6 (HEX4), S and Cout on the LEDs
def pb_sum(p, a):
    b, k, g = p
    c, s = 0, 0
    for i in range(4):
        x, y = (a >> i) & 1, (b >> i) & 1
        gi, pi = x & y, x | y
        if i == k:
            pi = [x | y, x ^ y, x & y][g]
        s |= (x ^ y ^ c) << i
        c = gi | (pi & c)
    return s | (c << 4)
# the AND drawn 4 times as often (2026-12-08, lecturer): the adder is right in 1/3 of the variants
VPB = [(b, k, g) for k in (1, 2, 3) for g in (0, 1, 2, 2, 2, 2) for b in range(16) if b & ((1 << k) - 1)]
VPB = random.Random(96).sample(VPB, len(VPB))
QS.append(tq("PBUG", "מעביר שנבנה משער אחר", VPB, n=1, data=lambda p, k, x: [p[0]], inputs=[9, 8, 7, 6], echo={4: [9, 8, 7, 6]},
    nleds=5, leds=lambda p, k, a: [(pb_sum(p, a) >> i) & 1 for i in range(5)],
    reveal={1: ([0], 0, 1, "hex"), 2: ([1], 0, 2, "hex")},
    describe=lambda p: f"B = {p[0]}, column {p[1]} P = {['OR', 'XOR', 'AND'][p[2]]}",
    B=["display:   HEX5 = B", "switches:   A = SW9..SW6 (HEX4)", "lamps:   S = LEDR3..LEDR0     Cout = LEDR4",
       "answer:   SW0 = always correct, then SW1 SW0 = the column (0 = correct)",
       "after a right answer:   HEX0 = 1 / 0     HEX1 = column"],
    steps=[(["@G", "הספרות בתצוגה בבסיס 16:", HEXDIG, "בלוח מחבר הצצה קדימה (קארי לוקאהד אדר) של 4 ביטים:",
             "Ci = Gi + Pi C(i-1)     Si = Ai ^ Bi ^ C(i-1)",
             "המספר השני קבוע ונתון בתצוגה. את המספר הראשון אתם בוחרים במתגי הכניסה:", "HEX5 = B     A = SW9..SW6 = HEX4",
             "הנורות (לדים) מראות מה המחבר (אדר) מחשב:", "S = LEDR3..LEDR0     Cout = LEDR4",
             "בעמודה אחת המעביר (פרופגייט) נבנה משער מוסתר, אחד מאלה:", "Pi = Ai + Bi     or     Pi = Ai ^ Bi     or     Pi = Ai Bi",
             "@Q", "נסו כמה ערכים של המספר הראשון, והשוו את הנורות לחיבור שאתם מחשבים ביד.", "האם המחבר נותן תמיד סכום נכון?",
             "@A", "נכון תמיד - הרימו:", "SW0", "טועה לפעמים - השאירו למטה."] + KEY +
            ["אחרי תשובה נכונה יופיע:", "HEX0 = 1 (always correct)     HEX0 = 0 (sometimes wrong)",
             "@H", "רמז: המעביר (פרופגייט) חשוב רק כשנשא (קארי) נכנס לעמודה ובעמודה בדיוק ביט אחד הוא 1. נסו מקרים כאלה."],
            lambda q, p: (int(p[2] != 2), 0x1)),
           (["@G", "אותו מחבר (אדר). עמודה 0 היא הימנית.",
             "עמודה 0 לא באפשרויות: נשא הכניסה (קארי אין) אליה הוא 0, ולכן המעביר (פרופגייט) שלה לא משנה כלום.",
             "@Q", "באיזו עמודה התקלה? אם המחבר נכון תמיד, התשובה היא 0.",
             "@A", "שימו את מספר העמודה בבינארי על מתגי התשובה:", "SW1 SW0 = column",
             "always correct = 00     column 1 = 01     column 2 = 10     column 3 = 11", UPONE] + KEY +
            ["אחרי תשובה נכונה יופיע מספר העמודה:", "HEX1 = column",
             "@H", "רמז: מצאו ערך שבו הנורות (לדים) טועות, ובדקו דרך איזו עמודה הנשא (קארי) היה צריך לעבור."],
            lambda q, p: (p[1] if p[2] == 2 else 0, 0x3))]))

# Q29: the delay of a CLA with k-bit blocks; three data pages (SW9 = page 2, SW8 = page 3, SW8 wins); tCLA in decimal
VCL = rv(93, 200, lambda r: (r.randint(1, 9), r.randint(1, 9), r.randint(1, 9), r.randint(1, 9), r.choice((8, 16, 32)), r.choice((2, 4))))
def tcla(p):
    return p[0] + p[1] + (p[4] // p[5] - 1) * p[2] + p[5] * p[3]
def clpage(p, x):				# x = SW9 SW8
    if x & 1:
        return [p[3], 0, 0]
    if x == 2:
        return [p[4] // 10, p[4] % 10, p[5]]
    return [p[0], p[1], p[2]]
QS.append(tq("CLADELAY", "השהיה של מחבר הצצה קדימה", VCL, n=3, inputs=[9, 8], data=lambda p, k, x: clpage(p, x),
    reveal={1: ([2, 1, 0], 0, 8, "dec")},
    describe=lambda p: f"tpg {p[0]} tpg_block {p[1]} tAND_OR {p[2]} tFA {p[3]} N {p[4]} k {p[5]}: tCLA {tcla(p)}",
    B=["page switches:   SW9 = page 2     SW8 = page 3 (SW8 wins)",
       "page 1:   HEX5 = tpg     HEX4 = tpg_block     HEX3 = tAND_OR", "page 2:   HEX5 HEX4 = N     HEX3 = k",
       "page 3:   HEX5 = tFA     HEX4 = HEX3 = 0", "answer:   SW7..SW0 = tCLA (max 171)",
       "after a right answer:   HEX2 HEX1 HEX0 = tCLA (decimal)", "the LEDs are off"],
    steps=[(["@G", "נתון מחבר הצצה קדימה (קארי לוקאהד אדר) שבנוי מבלוקים.",
             "ההשהיות (דיליי) של החלקים בננו-שניות, בשלושה דפים. מתגי הדף בוחרים דף:",
             "page 1 (SW9, SW8 down):   HEX5 = tpg     HEX4 = tpg_block     HEX3 = tAND_OR",
             "page 2 (SW9 up):   HEX5 HEX4 = N     HEX3 = k", "page 3 (SW8 up):   HEX5 = tFA     HEX4 = HEX3 = 0 (not used)",
             "N = bits of the adder (decimal)     k = bits in a block", "כל הספרות בתצוגה בעשרוני.",
             "@Q", "חשבו את ההשהיה (דיליי) של המחבר כולו:", "tCLA = tpg + tpg_block + (N/k - 1) tAND_OR + k tFA",
             "@A", "שימו את התוצאה בבינארי על מתגי התשובה:", "SW7..SW0 = tCLA",
             "128 = SW7   64 = SW6   32 = SW5   16 = SW4   8 = SW3   4 = SW2   2 = SW1   1 = SW0", UPONE] + KEY +
            ["אחרי תשובה נכונה תופיע ההשהיה בעשרוני:", "HEX2 HEX1 HEX0 = tCLA (ns)",
             "@H", "רמז: קודם חשבו כמה בלוקים יש:", "N/k",
             "הנשא (קארי) קופץ על כל הבלוקים חוץ מהאחרון, ובבלוק האחרון עובר דרך מחבר מלא (פול אדר) לכל ביט."],
            lambda q, p: (tcla(p), 0xFF))]))

# Q30: one prefix cell on SW9..SW6; 4 lamps = G, P (0 in a gray cell), G_hi + G_lo, P_hi + P_lo in a hidden order
VCE = [(perm, black) for perm in PERM4 for black in range(2)]
def cell4(p, r, k):				# k = 0 G, 1 P, 2 G_hi + G_lo, 3 P_hi + P_lo
    gh, ph, gl_, pl = (r >> 3) & 1, (r >> 2) & 1, (r >> 1) & 1, r & 1
    return [cell(p[1], r)[0], cell(p[1], r)[1], gh | gl_, ph | pl][k]
QS.append(tq("PREFIXCELL", "תא של מחבר תחיליות", VCE, inputs=[9, 8, 7, 6], nleds=4,
    leds=lambda p, k, x: [cell4(p, x, p[0][i]) for i in range(4)],
    reveal={1: ([0], 0, 2, "hex"), 2: ([1], 0, 1, "hex")},
    describe=lambda p: f"G on LEDR{p[0].index(0)}, P on LEDR{p[0].index(1)}, {'black' if p[1] else 'gray'} cell",
    B=["switches:   G_i:k = SW9     P_i:k = SW8     G_k-1:j = SW7     P_k-1:j = SW6",
       "lamps:   LEDR3..LEDR0 = G, P, G_hi + G_lo, P_hi + P_lo in a hidden order (P = 0 in a gray cell)",
       "answer:   SW1 SW0 = the G lamp, then SW0 = black", "after a right answer:   HEX0 = G lamp     HEX1 = 1 black / 0 gray"],
    steps=[(["@G", "בלוח תא אחד של מחבר תחיליות (פריפיקס אדר). ארבע הכניסות שלו במתגי הכניסה:",
             "G_i:k = SW9     P_i:k = SW8     G_k-1:j = SW7     P_k-1:j = SW6",
             "התא מחשב מייצר (ג'נרייט) ומעביר (פרופגייט) של הבלוק כולו:", "G_i:j = G_i:k + P_i:k G_k-1:j", "P_i:j = P_i:k P_k-1:j",
             "בלוח ארבע נורות (לדים): המייצר, המעביר, ושתי נורות של שערים אחרים של אותן כניסות, בסדר מוסתר:",
             "LEDR3     LEDR2     LEDR1     LEDR0",
             "@Q", "בחרו צירופים של הכניסות, ומצאו איזו נורה היא המייצר (ג'נרייט).",
             "@A", "שימו את מספר הנורה בבינארי על מתגי התשובה:", "SW1 SW0 = LED number",
             "LEDR0 = 00     LEDR1 = 01     LEDR2 = 10     LEDR3 = 11", UPONE] + KEY +
            ["אחרי תשובה נכונה יופיע מספר הנורה:", "HEX0 = LED number",
             "@H", "רמז: לכל צירוף שאתם בוחרים, חשבו לפי הנוסחה מה המייצר (ג'נרייט) צריך להיות, ופסלו נורות שלא מסכימות."],
            lambda q, p: (p[0].index(0), 0x3)),
           (["@G", "אותו תא.", "תא שחור (בלאק סל) מחשב גם מייצר (ג'נרייט) וגם מעביר (פרופגייט).",
             "תא אפור (גריי סל), בשורה האחרונה של העץ, מחשב רק מייצר: אין לו יציאת מעביר, והנורה שלה כבויה תמיד.",
             "@Q", "איזה תא בלוח: שחור או אפור?",
             "@A", "שחור - הרימו:", "SW0", "אפור - השאירו למטה."] + KEY +
            ["אחרי תשובה נכונה יופיע:", "HEX1 = 1 (black)     HEX1 = 0 (gray)",
             "@H", "רמז: מתי המעביר (פרופגייט) של תא שחור חייב להיות 1? שימו צירוף כזה, ובדקו אם יש נורה שמתנהגת כמו המעביר."],
            lambda q, p: (p[1], 0x1))]))

# Q31: the prefix tree of 4 columns: level 1 pair 3:2, pair 1:0, then level 2 block 3:0; each a 2-bit G P on SW1 SW0
VPT = balanced(_ab, lambda p: gp2(p[0], p[1], 3, 0), 200, 94)
QS.append(tq("PREFIXTREE", "עץ התחיליות", VPT, n=2, data=lambda p, k, x: list(p),
    reveal={1: ([0], 0, 2, "hex"), 2: ([1], 0, 2, "hex"), 3: ([2], 0, 2, "hex")},
    describe=lambda p: f"A {p[0]:04b} B {p[1]:04b}: 3:2 {gp2(*p, 3, 2):02b} 1:0 {gp2(*p, 1, 0):02b} 3:0 {gp2(*p, 3, 0):02b}",
    B=["display:   HEX5 = A     HEX4 = B", "answer:   SW1 = G, SW0 = P of 3:2, then 1:0, then 3:0",
       "after a right answer:   HEX0 = G3:2 P3:2     HEX1 = G1:0 P1:0     HEX2 = G3:0 P3:0", "no input switches, the LEDs are off"],
    steps=[(["@G", "הספרות בתצוגה בבסיס 16:", HEXDIG, "נתונים שני מספרים של 4 ביטים:", "HEX5 = A     HEX4 = B",
             "במחבר תחיליות (פריפיקס אדר) כל עמודה מחשבת קודם מייצר (ג'נרייט) ומעביר (פרופגייט):", "Gi = Ai Bi     Pi = Ai + Bi",
             "ברמה (לבל) 1 מחברים זוגות של עמודות. הזוג של עמודות 3 ו-2:", "G3:2 = G3 + P3 G2     P3:2 = P3 P2",
             "@Q", "חשבו את המייצר (ג'נרייט) והמעביר (פרופגייט) של הזוג הזה.",
             "@A", "שימו אותם על מתגי התשובה:", "SW1 = G3:2     SW0 = P3:2", UPONE] + KEY +
            ["אחרי תשובה נכונה יופיעו שני הביטים כמספר:", "HEX0 = G3:2 P3:2",
             "@H", "רמז: כתבו את שני המספרים בבינארי, ומצאו את המייצר (ג'נרייט) והמעביר (פרופגייט) של עמודות 3 ו-2."],
            lambda q, p: (gp2(p[0], p[1], 3, 2), 0x3)),
           (["@G", "אותם מספרים. עכשיו הזוג של עמודות 1 ו-0, ברמה (לבל) 1:", "HEX5 = A     HEX4 = B", "G1:0 = G1 + P1 G0     P1:0 = P1 P0",
             "@Q", "חשבו את המייצר (ג'נרייט) והמעביר (פרופגייט) של הזוג הזה.",
             "@A", "שימו אותם על מתגי התשובה:", "SW1 = G1:0     SW0 = P1:0", UPONE] + KEY +
            ["אחרי תשובה נכונה יופיעו שני הביטים כמספר:", "HEX1 = G1:0 P1:0"],
            lambda q, p: (gp2(p[0], p[1], 1, 0), 0x3)),
           (["@G", "ברמה (לבל) 2 מחברים את שני הזוגות לבלוק אחד. הזוגות שמצאתם בתצוגה:", "HEX0 = G3:2 P3:2     HEX1 = G1:0 P1:0",
             "G3:0 = G3:2 + P3:2 G1:0     P3:0 = P3:2 P1:0",
             "@Q", "חשבו את המייצר (ג'נרייט) והמעביר (פרופגייט) של הבלוק כולו.",
             "@A", "שימו אותם על מתגי התשובה:", "SW1 = G3:0     SW0 = P3:0", UPONE] + KEY +
            ["אחרי תשובה נכונה יופיעו שני הביטים כמספר:", "HEX2 = G3:0 P3:0",
             "@H", "רמז: השתמשו רק בזוגות שבתצוגה, לא בעמודות הבודדות."],
            lambda q, p: (gp2(p[0], p[1], 3, 0), 0x3))]))
