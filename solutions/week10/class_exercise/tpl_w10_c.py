# -*- coding: utf-8 -*-
# Week 10 topic 1, the investigate questions (Q08-Q12, Q14, Q15, Q17) in the lecturer's template (2026-12-19).
# Same ideas as the old questions (a hidden number or a hidden order, found from the lamps), but with the slide's rule,
# a question, a binary answer and a hint on every screen (Itay Meny's principles), and no step that is copied from a lamp.
# Instructor only.
import itertools, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, "C:/DE10/solutions/week9/class_exercise")
from tpl_w9 import tq, balanced, HEXDIG, UPONE
from tpl_w10_a import alu, sv, CODES, SIGNED1, SIGNED2, PRESS

QS = []
OPS = ["add", "sub", "and", "or"]

def ans(sw, show, first=True, what="אותה"):	# the answer part of a screen: binary on the switches, KEY0, the reveal
    return (["@A", "שימו את התשובה בבינארי במתגים:" if first else "שימו אותה במתגים, במקום התשובה הקודמת:", sw, UPONE] + PRESS +
            [f"אחרי תשובה נכונה תראו {what} ב-", show])
def yesno(sw, show):
    return ["@A", "כן - הרימו את המתג. לא - השאירו אותו למטה:", sw] + PRESS + ["אחרי תשובה נכונה תראו את התשובה ב-", show]

# Q08, slide 3: a 2-bit ALU whose operation codes are mixed up; find the codes by trying inputs
VAC = list(itertools.permutations(range(4)))
def alu2(p, x):
    a, b, c = x >> 4, (x >> 2) & 3, x & 3
    return alu(p[c], a, b, 2)[0]
QS.append(tq("ALUCODES", "הקודים של ה-ALU", VAC, inputs=[9, 8, 7, 6, 5, 4], echo={5: [9, 8], 4: [7, 6], 3: [5, 4]},
    nleds=2, leds=lambda p, k, x: [(alu2(p, x) >> i) & 1 for i in range(2)],
    reveal={1: ([0], 0, 2, "hex"), 2: ([1], 0, 2, "hex"), 3: ([2], 0, 2, "hex")},
    describe=lambda p: " ".join(f"{c:02b}={OPS[p[c]]}" for c in range(4)),
    B=["switches:   A = SW9 SW8 (HEX5)     B = SW7 SW6 (HEX4)     ALUControl = SW5 SW4 (HEX3)", "lamps:   Result = LEDR1 LEDR0",
       "answer:   SW1 SW0 (the code of AND, then OR, then add)", "after a right answer:   HEX0 = AND     HEX1 = OR     HEX2 = add"],
    steps=[(["@G", "שקף 3: יחידת חישוב (אי-אל-יו) עושה ארבע פעולות, ואות הבקרה (קונטרול) בוחר אחת מהן:",
             "add     sub     AND     OR", "בלוח יחידת חישוב של 2 ביטים, אבל הקודים של הפעולות מעורבבים.",
             "הכניסות על המתגים, והן מוצגות בתצוגה:", "A = SW9 SW8 (HEX5)     B = SW7 SW6 (HEX4)     ALUControl = SW5 SW4 (HEX3)",
             "התוצאה (ריזולט) בנורות:", "Result = LEDR1 LEDR0",
             "@Q", "נסו מספרים, ומצאו איזה קוד עושה וגם (אנד).", "ALUControl of AND = ?"] +
            ans("SW1 SW0 = ALUControl", "HEX0") +
            ["@H", "רמז: בחרו מספרים שכל פעולה נותנת להם תוצאה אחרת, ועברו על ארבעת הקודים:", "A = 11     B = 01",
             "11 + 01 = 00     11 - 01 = 10     11 AND 01 = 01     11 OR 01 = 11"],
            lambda q, p: (p.index(2), 0x3)),
           (["@G", "אותו לוח. הקוד של וגם (אנד) מוצג ב-", "HEX0", "@Q", "מה הקוד של או (אור)?", "ALUControl of OR = ?"] +
            ans("SW1 SW0 = ALUControl", "HEX1", False) + ["@H", "רמז: אותם מספרים מהרמז הקודם. או (אור) נותן 1 בכל ביט שיש בו 1."],
            lambda q, p: (p.index(3), 0x3)),
           (["@G", "אותו לוח. נשארו שני קודים: חיבור (אד) וחיסור (סאב).", "@Q", "מה הקוד של חיבור?", "ALUControl of add = ?"] +
            ans("SW1 SW0 = ALUControl", "HEX2", False) +
            ["@H", "רמז: חיבור וחיסור נותנים אותה תוצאה כשהמספר השני הוא 00 או 10. נסו:", "B = 01"],
            lambda q, p: (p.index(0), 0x3))]))

# Q09, slides 3-5: an ALU with a hidden operation and a hidden B; which operation, then B
VAF, _seen = [], set()
for _op in (0, 2, 3):
    for _b in range(1, 15):
        _t = tuple(alu(_op, a, _b)[0] for a in range(16))
        if _t not in _seen:				# A - B looks like A + (16 - B): keep the add
            _seen.add(_t); VAF.append((_op, _b))
OPC = "0 = add     2 = AND     3 = OR"
QS.append(tq("ALUHIDDEN", "פעולה ומספר מוסתרים", VAF, inputs=[9, 8, 7, 6], echo={5: [9, 8, 7, 6]},
    nleds=4, leds=lambda p, k, a: [(alu(p[0], a, p[1])[0] >> i) & 1 for i in range(4)],
    reveal={1: ([0], 0, 2, "hex"), 2: ([1], 0, 4, "hex")}, describe=lambda p: f"{OPS[p[0]]} with B = {p[1]}",
    B=["switches:   A = SW9..SW6 (HEX5)", "lamps:   Result = LEDR3..LEDR0 (the operation and B hidden)",
       "answer:   SW1 SW0 = the operation (0 add, 2 AND, 3 OR), then SW3..SW0 = B", "after a right answer:   HEX0 = the operation     HEX1 = B"],
    steps=[(["@G", "בלוח יחידת חישוב (אי-אל-יו) של 4 ביטים. הפעולה והמספר השני מוסתרים.",
             "המספר הראשון על המתגים, והוא מוצג בתצוגה:", "A = SW9 SW8 SW7 SW6     HEX5 = A", "התוצאה (ריזולט) בנורות:", "Result = LEDR3..LEDR0",
             "@Q", "נסו מספרים, ומצאו איזו פעולה היחידה עושה.", "Result = A ? B", OPC] +
            ans("SW1 SW0 = 0, 2 or 3", "HEX0") +
            ["@H", "רמז: נסו את המספרים 0000 ו-1111. איזו פעולה נותנת תמיד 0000 על אחד מהם, ואיזו תמיד 1111?",
             "חיסור של המספר המוסתר נראה בדיוק כמו חיבור של 16 פחות המספר, ולכן זה תמיד חיבור."],
            lambda q, p: (p[0], 0x3)),
           (["@G", "אותו לוח. הפעולה שמצאתם מוצגת ב-", "HEX0", "@Q", "מה המספר המוסתר?", "B = ?"] +
            ans("SW3 SW2 SW1 SW0 = B", "HEX1", False) +
            ["@H", "רמז: איזה מספר ראשון משאיר את המספר המוסתר כמו שהוא, בפעולה שמצאתם?"],
            lambda q, p: (p[1], 0xF))]))

# Q10, slide 9: the Z flag of A AND (a hidden mask); find the mask, then count the A that give Z = 1
QS.append(tq("ZEROAND", "דגל האפס בפעולת וגם", list(range(1, 16)), inputs=[9, 8, 7, 6], echo={5: [9, 8, 7, 6]},
    nleds=1, leds=lambda b, k, a: [alu(2, a, b)[2]],
    reveal={1: ([0], 0, 4, "hex"), 2: ([2, 1], 0, 5, "dec")}, describe=lambda b: f"Z of A AND {b:04b}: {1 << (4 - bin(b).count('1'))} A",
    B=["switches:   A = SW9..SW6 (HEX5)", "lamp:   Z of A AND B = LEDR0 (B hidden)", "answer:   SW3..SW0 = B, then SW4..SW0 = how many A give Z = 1",
       "after a right answer:   HEX0 = B     HEX2 HEX1 = the count (decimal)"],
    steps=[(["@G", "שקף 9: דגל האפס (זירו) דולק כשכל הביטים של התוצאה 0:", "Z = 1  <=>  Result = 0000",
             "בלוח יחידת חישוב (אי-אל-יו) שעושה וגם (אנד) בין המספר שעל המתגים למספר מוסתר:", "Result = A AND B     A = SW9..SW6 (HEX5)",
             "הנורה מראה רק את דגל האפס:", "Z = LEDR0",
             "@Q", "נסו מספרים, ומצאו את המספר המוסתר.", "B = ?"] +
            ans("SW3 SW2 SW1 SW0 = B", "HEX0") +
            ["@H", "רמז: שימו מספר עם ביט 1 אחד בלבד. הדגל כבוי רק אם גם במספר המוסתר יש 1 באותו מקום:", "0001     0010     0100     1000"],
            lambda q, b: (b, 0xF)),
           (["@G", "המספר המוסתר מוצג עכשיו ב-", "HEX0", "@Q", "בלי לנסות: לכמה מ-16 המספרים שעל המתגים דגל האפס דולק?"] +
            ans("SW4 SW3 SW2 SW1 SW0 = count", "HEX2 HEX1", False, "אותה בעשרוני") +
            ["@H", "רמז: הדגל דולק כשבכל מקום שיש 1 במספר המוסתר, יש 0 במספר הראשון. בשאר המקומות הביט חופשי: 0 או 1."],
            lambda q, b: (1 << (4 - bin(b).count("1")), 0x1F))]))

# Q11, slides 6-12: A - (hidden B), the four flags on the lamps in a hidden order; which lamp is Z, which N, then B
VFL = random.Random(101).sample([(perm, b) for perm in itertools.permutations(range(4)) for b in (3, 5, 6, 9, 10, 12)], 144)
QS.append(tq("FLAGLEDS", "דגלי ה-ALU", VFL, inputs=[9, 8, 7, 6], echo={5: [9, 8, 7, 6]},
    nleds=8, leds=lambda p, k, a: [alu(1, a, p[1])[1 + p[0][i]] for i in range(4)] + [(alu(1, a, p[1])[0] >> i) & 1 for i in range(4)],
    reveal={1: ([0], 0, 2, "hex"), 2: ([1], 0, 2, "hex"), 3: ([2], 0, 4, "hex")},
    describe=lambda p: f"A - {p[1]}; " + " ".join(f"LEDR{i}={'NZCV'[p[0][i]]}" for i in range(4)),
    B=["switches:   A = SW9..SW6 (HEX5)", "lamps:   Result = A - B = LEDR7..LEDR4     the flags N Z C V = LEDR3..LEDR0 in a hidden order",
       "answer:   SW1 SW0 = the lamp of Z, then of N; then SW3..SW0 = B", "after a right answer:   HEX0 = Z lamp     HEX1 = N lamp     HEX2 = B"],
    steps=[(["@G", "בלוח יחידת חישוב (אי-אל-יו) שמחסרת מהמספר שעל המתגים מספר מוסתר:",
             "Result = A - B     A = SW9..SW6 (HEX5)", "התוצאה (ריזולט) בנורות:", "Result = LEDR7..LEDR4",
             "ארבעת הדגלים (פלאגס) בנורות האחרות, בסדר מעורבב:", "N Z C V = LEDR3..LEDR0 (in some order)",
             "@Q", "איזו נורה היא דגל האפס (זירו), שדולק כשהתוצאה 0000?", "Z = LEDR ?"] +
            ans("SW1 SW0 = the lamp number", "HEX0") +
            ["@H", "רמז: שנו את המספר שעל המתגים עד שהתוצאה בנורות 0000. איזו נורה נדלקה רק אז?"],
            lambda q, p: (p[0].index(1), 0x3)),
           (["@G", "אותו לוח. הנורה של דגל האפס מוצגת ב-", "HEX0", "דגל השלילי (נגטיב) הוא הביט השמאלי של התוצאה:", "N = Result3",
             "@Q", "איזו נורה היא דגל השלילי?", "N = LEDR ?"] +
            ans("SW1 SW0 = the lamp number", "HEX1", False) +
            ["@H", "רמז: איזו נורה דולקת תמיד יחד עם הנורה השמאלית של התוצאה?", "LEDR7"],
            lambda q, p: (p[0].index(0), 0x3)),
           (["@G", "אותו לוח.", "@Q", "מה המספר המוסתר?", "B = ?"] +
            ans("SW3 SW2 SW1 SW0 = B", "HEX2", False) +
            ["@H", "רמז: מתי התוצאה אפס? אז שני המספרים שווים."],
            lambda q, p: (p[1], 0xF))]))

# Q12, slide 10: the C flag of A - (hidden B); C = 1 when A >= B unsigned. Find B, then count the A that give C = 1
QS.append(tq("CARRYC", "דגל הנשא בחיסור", list(range(1, 16)), inputs=[9, 8, 7, 6], echo={5: [9, 8, 7, 6]},
    nleds=1, leds=lambda b, k, a: [alu(1, a, b)[3]],
    reveal={1: ([0], 0, 4, "hex"), 2: ([2, 1], 0, 5, "dec")}, describe=lambda b: f"C of A - {b}: {16 - b} A",
    B=["switches:   A = SW9..SW6 (HEX5)", "lamp:   C of A - B = LEDR0 (B hidden)", "answer:   SW3..SW0 = B, then SW4..SW0 = how many A give C = 1",
       "after a right answer:   HEX0 = B     HEX2 HEX1 = the count (decimal)"],
    steps=[(["@G", "שקף 10: היחידה מחסרת בעזרת המחבר (אדר):", "A - B = A + ~B + 1",
             "דגל הנשא (קארי) הוא הנשא שיוצא מהמחבר.",
             "בלוח יחידת חישוב (אי-אל-יו) שמחסרת מהמספר שעל המתגים מספר מוסתר:", "Result = A - B     A = SW9..SW6 (HEX5)",
             "הנורה מראה רק את דגל הנשא:", "C = LEDR0",
             "@Q", "נסו מספרים מ-0000 למעלה. מה המספר הקטן ביותר שנותן נשא?", "B = ?"] +
            ans("SW3 SW2 SW1 SW0 = B", "HEX0") +
            ["@H", "רמז: בחיסור בלי סימן (אנסיינד), יש נשא בדיוק כשהמספר הראשון גדול מהשני או שווה לו:", "C = 1  <=>  A >= B",
             "המספר הקטן ביותר שנותן נשא הוא המספר המוסתר עצמו."],
            lambda q, b: (b, 0xF)),
           (["@G", "המספר המוסתר מוצג עכשיו ב-", "HEX0", "C = 1  <=>  A >= B",
             "@Q", "בלי לנסות: לכמה מ-16 המספרים שעל המתגים יש נשא?"] +
            ans("SW4 SW3 SW2 SW1 SW0 = count", "HEX2 HEX1", False, "אותה בעשרוני") +
            ["@H", "רמז: ספרו את המספרים מהמספר המוסתר ועד 15, כולל שניהם."],
            lambda q, b: (16 - b, 0x1F))]))

# Q14, slide 12: the V flag of A - (hidden signed B); find B, then count the A that overflow
QS.append(tq("OVFSUB", "גלישה בחיסור", list(range(1, 16)), inputs=[9, 8, 7, 6], echo={5: [9, 8, 7, 6]},
    nleds=1, leds=lambda b, k, a: [alu(1, a, b)[4]],
    reveal={1: ([0], 0, 4, "hex"), 2: ([1], 0, 4, "dec")}, describe=lambda b: f"V of A - ({sv(b)}): {abs(sv(b))} A",
    B=["switches:   A = SW9..SW6 (HEX5, signed)", "lamp:   V of A - B = LEDR0 (B hidden, signed)",
       "answer:   SW3..SW0 = B, then how many A overflow", "after a right answer:   HEX0 = B     HEX1 = the count"],
    steps=[(["@G", "שקף 12: בחיסור יש גלישה (אוברפלואו) כשלשני המספרים סימנים שונים, ולתוצאה סימן אחר מהמספר הראשון.",
             "בלוח יחידת חישוב (אי-אל-יו) שמחסרת מהמספר שעל המתגים מספר מוסתר. שניהם עם סימן (סיינד):",
             "Result = A - B     A = SW9..SW6 (HEX5)", "הנורה מראה רק את דגל הגלישה:", "V = LEDR0", SIGNED1, SIGNED2,
             "@Q", "נסו מספרים, ומצאו את המספר המוסתר.", "B = ?"] +
            ans("SW3 SW2 SW1 SW0 = B", "HEX0") +
            ["@H", "רמז: אם המספר המוסתר חיובי, הגלישה היא במספרים השליליים הקטנים: 1000, 1001, ...",
             "אם הוא שלילי, הגלישה היא במספרים החיוביים הגדולים: 0111, 0110, ..."],
            lambda q, b: (b, 0xF)),
           (["@G", "המספר המוסתר מוצג עכשיו ב-", "HEX0", "@Q", "בלי לנסות: לכמה מ-16 המספרים שעל המתגים יש גלישה?"] +
            ans("SW3 SW2 SW1 SW0 = count", "HEX1", False, "אותה בעשרוני") +
            ["@H", "רמז: התוצאה הנכונה צריכה להיות בין מינוס 8 ל-7. כמה מספרים מוציאים אותה מהטווח?",
             "-8 <= A - B <= 7"],
            lambda q, b: (abs(sv(b)), 0xF))]))

# Q15, slide 14: A and B hidden, the four flags of A - B on the lamps; combined comparisons (not one flag to copy)
def flg(p):
    return alu(1, p[0], p[1])[1:]
def cmp3(p):
    a, b = p
    return int(sv(a) <= sv(b)), int(a > b), int(sv(a) > sv(b))
VCF = balanced([(a, b) for a in range(16) for b in range(16)], cmp3, 200, 102)
QS.append(tq("CMPFLAGS", "השוואה לפי הדגלים", VCF, nleds=4, leds=lambda p, k, x: list(flg(p))[::-1],
    reveal={1: ([0], 0, 1, "hex"), 2: ([1], 0, 1, "hex"), 3: ([2], 0, 1, "hex")},
    describe=lambda p: f"A {p[0]:04b} B {p[1]:04b}, NZCV {''.join(map(str, flg(p)))}: {cmp3(p)}",
    B=["lamps:   N Z C V = LEDR3 LEDR2 LEDR1 LEDR0 (of A - B; A and B hidden)", "answer:   SW0 (signed A <= B, unsigned A > B, signed A > B)",
       "after a right answer:   HEX0     HEX1     HEX2", "no input switches"],
    steps=[(["@G", "שקף 14: מחסרים, ומהדגלים (פלאגס) יודעים איזה מספר קטן יותר:", "A - B",
             "A = B  <=>  Z = 1", "signed A < B  <=>  N ^ V = 1", "unsigned A < B  <=>  C = 0",
             "בלוח שני מספרים מוסתרים. הנורות מראות רק את הדגלים של ההפרש:", "N Z C V = LEDR3 LEDR2 LEDR1 LEDR0",
             "@Q", "האם המספר הראשון קטן מהשני או שווה לו, כשהמספרים עם סימן (סיינד)?", "signed A <= B ?"] +
            yesno("SW0 = (A <= B)", "HEX0") +
            ["@H", "רמז: קטן או שווה זה קטן, או שווה. חברו שתי שורות מהטבלה:", "(N ^ V) | Z"],
            lambda q, p: (cmp3(p)[0], 0x1)),
           (["@G", "אותם דגלים.", "@Q", "האם המספר הראשון גדול מהשני, כשהמספרים בלי סימן (אנסיינד)?", "unsigned A > B ?"] +
            yesno("SW0 = (A > B)", "HEX1") +
            ["@H", "רמז: גדול זה לא קטן, וגם לא שווה:", "C & ~Z"],
            lambda q, p: (cmp3(p)[1], 0x1)),
           (["@G", "אותם דגלים.", "@Q", "האם המספר הראשון גדול מהשני, כשהמספרים עם סימן?", "signed A > B ?"] +
            yesno("SW0 = (A > B)", "HEX2") +
            ["@H", "רמז: זה ההפך של התשובה לשלב הראשון:", "~((N ^ V) | Z)"],
            lambda q, p: (cmp3(p)[2], 0x1))]))

# Q17, slides 16-17: SLT with or without the overflow fix, B hidden; which one, then B
def slt(p, a):
    _, n, _, _, v = alu(1, a, p[0])
    return n ^ v if p[1] else n
VSL = [(b, fx) for b in range(1, 16) for fx in range(2)]
VSL = [p for p in VSL if p[1] or any(slt(p, a) != slt((p[0], 1), a) for a in range(16))]
QS.append(tq("SLTFIX", "SLT: עם תיקון הגלישה או בלי", VSL, inputs=[9, 8, 7, 6], echo={5: [9, 8, 7, 6]},
    nleds=1, leds=lambda p, k, a: [slt(p, a)],
    reveal={1: ([0], 0, 1, "hex"), 2: ([1], 0, 4, "hex")}, describe=lambda p: f"B = {p[0]:04b}, SLT = {'N ^ V' if p[1] else 'N (no fix)'}",
    B=["switches:   A = SW9..SW6 (HEX5, signed)", "lamp:   SLT = LEDR0 (B hidden)", "answer:   SW0 = fixed (N ^ V) or not (N), then SW3..SW0 = B",
       "after a right answer:   HEX0 = fixed     HEX1 = B"],
    steps=[(["@G", "שקפים 16-17: פעולת ההשוואה (אס-אל-טי) נותנת 1 כשהמספר הראשון קטן מהשני, עם סימן (סיינד):",
             "Result = (A < B) ? 1 : 0", "בלי תיקון היא בודקת רק את דגל השלילי (נגטיב), ועם תיקון גם את דגל הגלישה (אוברפלואו):",
             "no fix:  N          fixed:  N ^ V",
             "בלוח הפעולה עם מספר מוסתר:", "A = SW9..SW6 (HEX5)     SLT = LEDR0", SIGNED1, SIGNED2,
             "@Q", "נסו מספרים. האם יש בה תיקון של הגלישה?"] +
            yesno("SW0 = fixed", "HEX0") +
            ["@H", "רמז: בלי תיקון התשובה שגויה רק כשיש גלישה. נסו את הקצוות:", "0111     1000"],
            lambda q, p: (p[1], 0x1)),
           (["@G", "אותו לוח. מה שמצאתם מוצג ב-", "HEX0", "@Q", "מה המספר המוסתר?", "B = ?"] +
            ans("SW3 SW2 SW1 SW0 = B", "HEX1", False) +
            ["@H", "רמז: כשאין גלישה, הנורה דולקת בדיוק כשהמספר הראשון קטן מהמוסתר.", "עברו על המספרים מ-1000 (מינוס 8) עד 0111. איפה הנורה מפסיקה לדלוק?"],
            lambda q, p: (p[0], 0xF))]))
