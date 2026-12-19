# -*- coding: utf-8 -*-
# Week 10 in the lecturer's template, part a (2026-12-18): topic 1, the ALU and its flags. Instructor only.
# Same template as week 9 (tpl_w9.py: data on HEX5..HEX3, answer on the switches + KEY0, a right answer stays on
# HEX2..HEX0). These replace the questions of the same name in gen_w10.py, whose LEDs showed the answer.
# Q01..Q05 follow Itay Meny's review (email 2026-12-17): A on HEX5, B on HEX4, ALUControl on HEX3, nothing to copy.
import sys
sys.path.insert(0, "C:/DE10/solutions/week9/class_exercise")
from tpl_w9 import tq, balanced, HEXDIG, UPONE

def alu(op, a, b, n=4):				# result and the flags N Z C V of the slide's ALU (as gen_w10.alu)
    m = (1 << n) - 1
    if op in (0, 1):
        bb = b if op == 0 else (~b & m)
        s = a + bb + op
        res, c = s & m, s >> n
        v = int(((a >> (n - 1)) == (bb >> (n - 1))) and ((res >> (n - 1)) != (a >> (n - 1))))
    else:
        res, c, v = (a & b) if op == 2 else (a | b), 0, 0
    return res, res >> (n - 1), int(res == 0), c, v
def sv(x, n=4):
    return x - (1 << n) if x >> (n - 1) & 1 else x

CODES = "ALUControl:   00 = A + B     01 = A - B     10 = A AND B     11 = A OR B"
SIGNED1 = "מספר עם סימן (סיינד) של 4 ביטים: הספרות 8 ומעלה בתצוגה הן מספרים שליליים:"
SIGNED2 = "8 = -8   9 = -7   A = -6   b = -5   C = -4   d = -3   E = -2   F = -1"
PRESS = ["לחצו לבדיקה על הכפתור:", "KEY0"]
AB = [(a, b) for a in range(16) for b in range(16)]
QS = []

# Q01, slides 3-5: the ALU; A B and the step's ALUControl on the display; add, then OR, then subtract
CT1 = [0, 3, 1]
VAE = balanced([p for p in AB if len({alu(0, *p)[0], alu(3, *p)[0], alu(1, *p)[0]}) == 3], lambda p: (alu(0, *p)[3], p[0] >> 3, p[1] >> 3), 200, 1001)
QS.append(tq("ALUEX", "ה-ALU משקופיות 3-5", VAE, n=3, bystep=True, data=lambda p, k, x: [p[0], p[1], CT1[k - 1]],
    reveal={1: ([0], 0, 4, "hex"), 2: ([1], 0, 4, "hex"), 3: ([2], 0, 4, "hex")},
    describe=lambda p: f"A {p[0]:04b} B {p[1]:04b}: add {alu(0, *p)[0]:04b} or {alu(3, *p)[0]:04b} sub {alu(1, *p)[0]:04b}",
    B=["display:   HEX5 = A     HEX4 = B     HEX3 = ALUControl (0 = 00, 3 = 11, 1 = 01)", "answer:   Result = SW3..SW0, every step",
       "after a right answer:   HEX0 = A + B     HEX1 = A OR B     HEX2 = A - B", "no input switches, the LEDs are off"],
    steps=[(["@G", "נתונה יחידת חישוב (אי-אל-יו) של 4 ביטים מהשקפים. אות הבקרה (קונטרול) בוחר את הפעולה:", CODES,
             "בתצוגה שני המספרים ואות הבקרה, בבסיס 16 (הקסדצימלי):", "HEX5 = A     HEX4 = B     HEX3 = ALUControl = 0 = 00",
             "הספרות בתצוגה בבסיס 16:", HEXDIG,
             "@Q", "איזו פעולה בוחר אות הבקרה שבתצוגה? חשבו את התוצאה (ריזולט), 4 ביטים.",
             "@A", "שימו את התוצאה בבינארי במתגים:", "SW3 SW2 SW1 SW0 = Result", UPONE] + PRESS +
            ["אחרי תשובה נכונה תראו את התוצאה ב-", "HEX0 = Result",
             "@H", "רמז: כתבו את שני המספרים בבינארי וחברו עמודה אחרי עמודה מימין. נשא (קארי) שיוצא משמאל נזרק: נשארים 4 ביטים."],
            lambda q, p: (alu(0, *p)[0], 0xF)),
           (["@G", "אותם שני מספרים. אות הבקרה (קונטרול) השתנה:", "HEX3 = ALUControl = 3 = 11", CODES,
             "@Q", "חשבו את התוצאה (ריזולט) של הפעולה החדשה.",
             "@A", "שימו אותה במתגים, במקום התשובה הקודמת:", "SW3 SW2 SW1 SW0 = Result", UPONE] + PRESS +
            ["אחרי תשובה נכונה תראו את התוצאה ב-", "HEX1 = Result",
             "@H", "רמז: פעולת או (אור) עובדת על כל ביט לבד: ביט של התוצאה הוא 1 אם לפחות אחד משני הביטים שמעליו 1."],
            lambda q, p: (alu(3, *p)[0], 0xF)),
           (["@G", "אותם שני מספרים. אות הבקרה (קונטרול) השתנה שוב:", "HEX3 = ALUControl = 1 = 01", CODES,
             "@Q", "חשבו את התוצאה (ריזולט), 4 ביטים.",
             "@A", "שימו אותה במתגים, במקום התשובה הקודמת:", "SW3 SW2 SW1 SW0 = Result", UPONE] + PRESS +
            ["אחרי תשובה נכונה תראו את התוצאה ב-", "HEX2 = Result",
             "@H", "רמז: היחידה מחסרת כך:", "A - B = A + ~B + 1", "הפכו כל ביט של המספר השני, חברו למספר הראשון, הוסיפו 1 ושמרו 4 ביטים."],
            lambda q, p: (alu(1, *p)[0], 0xF))]))

# Q02, slide 5: the adder inside the ALU when it subtracts; ~B, then the sum (Itay: ask ~B first)
VAD = balanced([p for p in AB if alu(1, *p)[0] != ~p[1] & 15], lambda p: (alu(1, *p)[3], p[1] >> 3), 200, 1002)
QS.append(tq("ADDCEX", "המחבר שבתוך ה-ALU", VAD, n=3, data=lambda p, k, x: [p[0], p[1], 1],
    reveal={1: ([0], 0, 4, "hex"), 2: ([1], 0, 4, "hex")},
    describe=lambda p: f"A {p[0]:04b} B {p[1]:04b}: ~B {~p[1] & 15:04b} sum {alu(1, *p)[0]:04b}",
    B=["display:   HEX5 = A     HEX4 = B     HEX3 = ALUControl0 = 1 (subtract)", "answer:   ~B = SW3..SW0, then Sum = SW3..SW0",
       "after a right answer:   HEX0 = ~B     HEX1 = Sum", "no input switches, the LEDs are off"],
    steps=[(["@G", "בשקף 5: בתוך יחידת החישוב (אי-אל-יו) יש מחבר (אדר) אחד. הביט הימני של אות הבקרה בוחר:",
             "ALUControl0 = 0:   Sum = A + B         (Cin = 0)", "ALUControl0 = 1:   Sum = A + ~B + 1    (Cin = 1)",
             "בתצוגה:", "HEX5 = A     HEX4 = B     HEX3 = ALUControl0 = 1", "הספרות בתצוגה בבסיס 16:", HEXDIG,
             "@Q", "היחידה מחסרת. מה הכניסה השנייה של המחבר?", "~B = ?",
             "@A", "שימו אותה בבינארי במתגים:", "SW3 SW2 SW1 SW0 = ~B", UPONE] + PRESS +
            ["אחרי תשובה נכונה תראו אותה ב-", "HEX0 = ~B",
             "@H", "רמז: המהפך (נוט) הופך כל ביט של המספר השני: 0 נהיה 1 ו-1 נהיה 0."],
            lambda q, p: (~p[1] & 15, 0xF)),
           (["@G", "אותם מספרים. הכניסה השנייה שחישבתם מוצגת ב-", "HEX0 = ~B", "ונשא הכניסה (קארי אין) הוא 1:",
             "Sum = A + ~B + 1",
             "@Q", "חשבו את הסכום (סאם) שיוצא מהמחבר, 4 ביטים.",
             "@A", "שימו אותו במתגים, במקום התשובה הקודמת:", "SW3 SW2 SW1 SW0 = Sum", UPONE] + PRESS +
            ["אחרי תשובה נכונה תראו אותו ב-", "HEX1 = Sum",
             "@H", "רמז: חברו בבינארי את המספר הראשון ואת המספר ההפוך, והוסיפו 1 בעמודה הימנית. נשא שיוצא משמאל נזרק.",
             "בדיקה: זה צריך להיות ההפרש:", "A - B"],
            lambda q, p: (alu(1, *p)[0], 0xF))]))

# Q03, slides 6-10: the flags; N of A - B, Z of A AND B, C of A + B (balanced so each flag is 1 for about half)
CT3 = [1, 2, 0]
VFG = balanced(AB, lambda p: (alu(1, *p)[1], alu(2, *p)[2], alu(0, *p)[3]), 200, 1003)
QS.append(tq("FLAGEX", "הדגלים משקופיות 6-10", VFG, n=3, bystep=True, data=lambda p, k, x: [p[0], p[1], CT3[k - 1]],
    reveal={1: ([0], 0, 1, "hex"), 2: ([1], 0, 1, "hex"), 3: ([2], 0, 1, "hex")},
    describe=lambda p: f"A {p[0]:04b} B {p[1]:04b}: N(A-B) {alu(1, *p)[1]} Z(A&B) {alu(2, *p)[2]} C(A+B) {alu(0, *p)[3]}",
    B=["display:   HEX5 = A     HEX4 = B     HEX3 = ALUControl (1 = 01, 2 = 10, 0 = 00)", "answer:   SW0 (N, then Z, then C)",
       "after a right answer:   HEX0 = N     HEX1 = Z     HEX2 = C", "no input switches, no flag LEDs"],
    steps=[(["@G", "נתונה יחידת החישוב (אי-אל-יו) מהשקפים, בלי נורות לדגלים (פלאגס):", CODES,
             "HEX5 = A     HEX4 = B     HEX3 = ALUControl = 1 = 01", "הספרות בתצוגה בבסיס 16:", HEXDIG,
             "שקף 8: דגל השלילי (נגטיב) הוא הביט השמאלי של התוצאה:", "N = Result3",
             "@Q", "חשבו את התוצאה בראש. האם הדגל דלוק?", "N = 1 ?",
             "@A", "כן - הרימו את המתג. לא - השאירו אותו למטה:", "SW0 = N"] + PRESS +
            ["אחרי תשובה נכונה תראו את הדגל ב-", "HEX0 = N",
             "@H", "רמז: חשבו ב-4 ביטים. מספיק לחשב את הביט השמאלי.", "A - B = A + ~B + 1"],
            lambda q, p: (alu(1, *p)[1], 0x1)),
           (["@G", "אותם מספרים, ואות בקרה (קונטרול) אחר:", "HEX3 = ALUControl = 2 = 10", CODES,
             "שקף 9: דגל האפס (זירו) הוא 1 כשכל 4 הביטים של התוצאה הם 0.",
             "@Q", "האם הדגל דלוק?", "Z = 1 ?",
             "@A", "כן - הרימו את המתג. לא - השאירו אותו למטה:", "SW0 = Z"] + PRESS +
            ["אחרי תשובה נכונה תראו את הדגל ב-", "HEX1 = Z",
             "@H", "רמז: בפעולת וגם (אנד) ביט של התוצאה 1 רק כששני הביטים מעליו 1. האם יש עמודה כזאת?"],
            lambda q, p: (alu(2, *p)[2], 0x1)),
           (["@G", "אותם מספרים, ואות בקרה (קונטרול) אחר:", "HEX3 = ALUControl = 0 = 00", CODES,
             "שקף 10: דגל הנשא (קארי) הוא הנשא שיוצא מהמחבר (אדר), משמאל לביט 3.",
             "@Q", "האם הדגל דלוק?", "C = 1 ?",
             "@A", "כן - הרימו את המתג. לא - השאירו אותו למטה:", "SW0 = C"] + PRESS +
            ["אחרי תשובה נכונה תראו את הדגל ב-", "HEX2 = C",
             "@H", "רמז: בחיבור יש נשא כשהסכום בלי סימן הוא 16 או יותר:", "A + B >= 16"],
            lambda q, p: (alu(0, *p)[3], 0x1))]))

# Q04, slides 11-13: overflow V of A + B, then of A - B (signed numbers; balanced on the two answers)
CT4 = [0, 1]
VOV = balanced(AB, lambda p: (alu(0, *p)[4], alu(1, *p)[4]), 200, 1004)
QS.append(tq("OVFEX", "דגל הגלישה משקופיות 11-13", VOV, n=3, bystep=True, data=lambda p, k, x: [p[0], p[1], CT4[k - 1]],
    reveal={1: ([0], 0, 1, "hex"), 2: ([1], 0, 1, "hex")},
    describe=lambda p: f"A {sv(p[0])} B {sv(p[1])}: V(A+B) {alu(0, *p)[4]} V(A-B) {alu(1, *p)[4]}",
    B=["display:   HEX5 = A     HEX4 = B (signed)     HEX3 = ALUControl (0 = 00, then 1 = 01)", "answer:   SW0 (V of A + B, then of A - B)",
       "after a right answer:   HEX0 = V of A + B     HEX1 = V of A - B", "no input switches, no flag LEDs"],
    steps=[(["@G", "גלישה (אוברפלואו): התוצאה הנכונה לא נכנסת ב-4 ביטים עם סימן, כלומר היא לא בין 8- ל-7.",
             "שקף 11: בחיבור יש גלישה כששני המספרים עם אותו סימן, והתוצאה עם הסימן ההפוך.",
             "HEX5 = A     HEX4 = B     HEX3 = ALUControl = 0 = 00", SIGNED1, SIGNED2,
             "@Q", "האם יש גלישה בחיבור?", "A + B",
             "@A", "כן - הרימו את המתג. לא - השאירו אותו למטה:", "SW0 = V"] + PRESS +
            ["אחרי תשובה נכונה תראו את הדגל ב-", "HEX0 = V",
             "@H", "רמז: המירו את שני המספרים לעשרוני עם סימן, חברו, ובדקו אם התוצאה בין 8- ל-7."],
            lambda q, p: (alu(0, *p)[4], 0x1)),
           (["@G", "אותם מספרים. עכשיו היחידה מחסרת:", "HEX3 = ALUControl = 1 = 01",
             "שקף 12: בחיסור יש גלישה כששני המספרים עם סימנים שונים, והתוצאה עם סימן שונה מהמספר הראשון.", SIGNED1, SIGNED2,
             "@Q", "האם יש גלישה בחיסור?", "A - B",
             "@A", "כן - הרימו את המתג. לא - השאירו אותו למטה:", "SW0 = V"] + PRESS +
            ["אחרי תשובה נכונה תראו את הדגל ב-", "HEX1 = V",
             "@H", "רמז: חשבו את ההפרש בעשרוני. אם הוא קטן מ-8- או גדול מ-7, יש גלישה."],
            lambda q, p: (alu(1, *p)[4], 0x1))]))

# Q05, slides 16-17: SLT with the overflow fix; A - B, then SLT (more boards where A - B overflows: N alone is wrong there)
def slt(a, b):
    _, n, _, _, v = alu(1, a, b)
    return n ^ v
CT5 = [1, 5]
VSL = balanced(AB, lambda p: (alu(1, *p)[4], slt(*p)), 200, 1005)
QS.append(tq("SLTEX", "SLT משקופיות 16-17", VSL, n=3, bystep=True, data=lambda p, k, x: [p[0], p[1], CT5[k - 1]],
    reveal={1: ([0], 0, 4, "hex"), 2: ([1], 0, 4, "hex")},
    describe=lambda p: f"A {sv(p[0])} B {sv(p[1])}: A-B {alu(1, *p)[0]:04b} V {alu(1, *p)[4]} SLT {slt(*p)}",
    B=["display:   HEX5 = A     HEX4 = B (signed)     HEX3 = ALUControl (1 = 001, then 5 = 101)", "answer:   Result = SW3..SW0, every step",
       "after a right answer:   HEX0 = A - B     HEX1 = SLT", "no input switches, the LEDs are off"],
    steps=[(["@G", "שקפים 16-17: יחידת החישוב (אי-אל-יו) עם פעולה חדשה, קטן-מ (אס-אל-טי), ואות בקרה (קונטרול) של 3 ביטים:",
             "000 = A + B   001 = A - B   010 = AND   011 = OR   101 = SLT",
             "HEX5 = A     HEX4 = B     HEX3 = ALUControl = 1 = 001", SIGNED1, SIGNED2,
             "@Q", "חשבו את התוצאה (ריזולט) של החיסור, 4 ביטים:", "A - B",
             "@A", "שימו אותה בבינארי במתגים:", "SW3 SW2 SW1 SW0 = Result", UPONE] + PRESS +
            ["אחרי תשובה נכונה תראו אותה ב-", "HEX0 = Result",
             "@H", "רמז:", "A - B = A + ~B + 1", "שמרו 4 ביטים."],
            lambda q, p: (alu(1, *p)[0], 0xF)),
           (["@G", "אותם מספרים. עכשיו:", "HEX3 = ALUControl = 5 = 101", "קטן-מ (אס-אל-טי) עם סימן:",
             "Result = (A < B) ? 0001 : 0000", "שקף 17: עם תיקון הגלישה (אוברפלואו) היחידה בודקת:", "A < B  <=>  N ^ V = 1",
             "החיסור שחישבתם מוצג ב-", "HEX0 = A - B",
             "@Q", "מה התוצאה (ריזולט)?",
             "@A", "שימו אותה במתגים, במקום התשובה הקודמת:", "SW3 SW2 SW1 SW0 = Result", UPONE] + PRESS +
            ["אחרי תשובה נכונה תראו אותה ב-", "HEX1 = Result",
             "@H", "רמז: השוו את שני המספרים בעשרוני עם סימן. אם יש גלישה, ביט הסימן של ההפרש מטעה."],
            lambda q, p: (slt(*p), 0xF))]))

# Q06, slide 14: comparisons from the flags of A - B; signed, then unsigned (the student computes the flags)
def lts(a, b):
    return slt(a, b)
def ltu(a, b):
    return 1 - alu(1, a, b)[3]
VCM = balanced(AB, lambda p: (lts(*p), ltu(*p), alu(1, *p)[2]), 200, 1006)
def nzcv(a, b):					# the flags of A - B as one number: N Z C V = bits 3..0
    _, n, z, c, v = alu(1, a, b)
    return n << 3 | z << 2 | c << 1 | v
# 2026-12-19 (Itay Meny): first all four flags of A - B, then the two comparisons from them
QS.append(tq("CMPEX", "השוואה מהטבלה של שקופית 14", VCM, n=2, data=lambda p, k, x: list(p),
    reveal={1: ([0], 0, 4, "hex"), 2: ([1], 0, 1, "hex"), 3: ([2], 0, 1, "hex")},
    describe=lambda p: f"A {p[0]:X} B {p[1]:X}: NZCV {nzcv(*p):04b} signed A<B {lts(*p)} unsigned A<B {ltu(*p)}",
    B=["display:   HEX5 = A     HEX4 = B", "answer:   SW3..SW0 = N Z C V of A - B, then SW0 (signed A < B, then unsigned A < B)",
       "after a right answer:   HEX0 = NZCV (hex)     HEX1 = signed A < B     HEX2 = unsigned A < B", "no input switches, no flag LEDs"],
    steps=[(["@G", "שקף 14: יחידת החישוב (אי-אל-יו) מחסרת, ומהדגלים (פלאגס) יודעים איזה מספר קטן יותר.", "A - B",
             "HEX5 = A     HEX4 = B", "הספרות בתצוגה בבסיס 16:", HEXDIG,
             "@Q", "חשבו את ההפרש, 4 ביטים. מה ארבעת הדגלים?", "N Z C V = ?",
             "@A", "שימו אותם במתגים:", "SW3 = N     SW2 = Z     SW1 = C     SW0 = V", UPONE] + PRESS +
            ["אחרי תשובה נכונה תראו אותם ב-", "HEX0 = N Z C V",
             "כספרה אחת בבסיס 16, למשל:", "1010 = A",
             "@H", "רמז: חסרו כמו המחבר: הפכו את המספר השני והוסיפו 1.", "A + ~B + 1",
             "N = Result3", "Z = 1 if Result = 0000", "C = carry out", "V = overflow"],
            lambda q, p: (nzcv(*p), 0xF)),
           (["@G", "אותם שני מספרים. הדגלים שחישבתם מוצגים ב-", "HEX0 = N Z C V",
             "עם סימן (סיינד):", "A < B  <=>  N ^ V = 1",
             "@Q", "האם המספר הראשון קטן מהשני, כשהמספרים עם סימן?", "A < B ?",
             "@A", "כן - הרימו את המתג. לא - השאירו אותו למטה:", "SW0 = (A < B)"] + PRESS +
            ["אחרי תשובה נכונה תראו את התשובה ב-", "HEX1",
             "@H", "רמז: בדקו גם בעשרוני.", SIGNED1, SIGNED2],
            lambda q, p: (lts(*p), 0x1)),
           (["@G", "אותם שני מספרים. עכשיו בלי סימן (אנסיינד), כלומר 0 עד 15:", "A < B  <=>  C = 0",
             "@Q", "האם המספר הראשון קטן מהשני, כשהמספרים בלי סימן?", "A < B ?",
             "@A", "כן - הרימו את המתג. לא - השאירו אותו למטה:", "SW0 = (A < B)"] + PRESS +
            ["אחרי תשובה נכונה תראו את התשובה ב-", "HEX2",
             "@H", "רמז: בלי סימן, הספרה הגבוהה בתצוגה היא 15, המספר הגדול ביותר. אותם ביטים, אבל הסדר יכול להתהפך."],
            lambda q, p: (ltu(*p), 0x1))]))

# Q07, slide 15: XOR; A XOR B, then A XOR 1111 (XOR with ones flips every bit)
VXR = balanced([p for p in AB if p[0] ^ p[1] != ~p[0] & 15], lambda p: bin(p[0] ^ p[1]).count("1"), 200, 1007)
QS.append(tq("XOREX", "XOR משקופית 15", VXR, n=2, data=lambda p, k, x: list(p),
    reveal={1: ([0], 0, 4, "hex"), 2: ([1], 0, 4, "hex")},
    describe=lambda p: f"A {p[0]:04b} B {p[1]:04b}: xor {p[0] ^ p[1]:04b} not A {~p[0] & 15:04b}",
    B=["display:   HEX5 = A     HEX4 = B", "answer:   SW3..SW0 (A XOR B, then A XOR 1111)",
       "after a right answer:   HEX0 = A XOR B     HEX1 = A XOR 1111", "no input switches, the LEDs are off"],
    steps=[(["@G", "שקף 15: פעולה נוספת של יחידת החישוב (אי-אל-יו), קסור (אקס-אור):", "Result = A XOR B",
             "ביט של התוצאה הוא 1 כששני הביטים שמעליו שונים.", "HEX5 = A     HEX4 = B", "הספרות בתצוגה בבסיס 16:", HEXDIG,
             "@Q", "חשבו את התוצאה (ריזולט), 4 ביטים.",
             "@A", "שימו אותה בבינארי במתגים:", "SW3 SW2 SW1 SW0 = Result", UPONE] + PRESS +
            ["אחרי תשובה נכונה תראו אותה ב-", "HEX0 = Result",
             "@H", "רמז: כתבו את המספר הראשון מעל השני בבינארי, ובכל עמודה כתבו 1 אם הביטים שונים."],
            lambda q, p: (p[0] ^ p[1], 0xF)),
           (["@G", "אותו מספר ראשון. עכשיו המספר השני הוא 1111:", "Result = A XOR 1111",
             "@Q", "חשבו את התוצאה (ריזולט).",
             "@A", "שימו אותה במתגים, במקום התשובה הקודמת:", "SW3 SW2 SW1 SW0 = Result", UPONE] + PRESS +
            ["אחרי תשובה נכונה תראו אותה ב-", "HEX1 = Result",
             "@H", "רמז: מה עושה קסור (אקס-אור) עם 1 לכל ביט? איזו פעולה אחרת עושה את אותו הדבר?"],
            lambda q, p: (~p[0] & 15, 0xF))]))

# Q13, slides 11-12: B hidden; A on the input switches; only the V lamp of A + B; find B, then compute 0111 + B
def ovf_add(a, b):
    return alu(0, a, b)[4]
QS.append(tq("OVERFLOWV", "דגל הגלישה", list(range(1, 16)), inputs=[9, 8, 7, 6], echo={5: [9, 8, 7, 6]},
    nleds=1, leds=lambda b, k, a: [ovf_add(a, b)],
    reveal={1: ([0], 0, 4, "hex"), 2: ([1], 0, 4, "hex")}, describe=lambda b: f"B = {b:04b} ({sv(b)}): 0111 + B = {(7 + b) & 15:04b}",
    B=["switches:   A = SW9..SW6 (HEX5)", "lamp:   V of A + B = LEDR0 (B hidden)", "answer:   SW3..SW0 (B, then 0111 + B)",
       "after a right answer:   HEX0 = B     HEX1 = 0111 + B"],
    steps=[(["@G", "בלוח יחידת חישוב (אי-אל-יו) שמחברת למספר שעל המתגים מספר מוסתר, עם סימן (סיינד):", "A = SW9 SW8 SW7 SW6     HEX5 = A",
             "הנורה מראה רק את דגל הגלישה (אוברפלואו) של החיבור:", "LEDR0 = V of A + B", SIGNED1, SIGNED2,
             "@Q", "נסו ערכים במתגים ומצאו את המספר המוסתר.",
             "@A", "שימו אותו על מתגי התשובה:", "SW3 SW2 SW1 SW0 = B", UPONE] + PRESS +
            ["אחרי תשובה נכונה תראו אותו ב-", "HEX0 = B",
             "@H", "רמז: נסו קודם את 0111 ואת 1000. מה המספר החיובי הקטן ביותר שנותן גלישה?",
             "בחיבור של שני מספרים חיוביים יש גלישה כשהסכום גדול מ-7."],
            lambda q, b: (b, 0xF)),
           (["@G", "המספר המוסתר מוצג עכשיו ב-", "HEX0 = B", "המספר הראשון הוא עכשיו המספר החיובי הגדול ביותר:", "A = 0111 = 7",
             "@Q", "חשבו את התוצאה (ריזולט), 4 ביטים:", "0111 + B",
             "@A", "שימו אותה במתגים, במקום התשובה הקודמת:", "SW3 SW2 SW1 SW0 = Result", UPONE] + PRESS +
            ["אחרי תשובה נכונה תראו אותה ב-", "HEX1 = Result",
             "@H", "רמז: חברו בבינארי ושמרו 4 ביטים. אם הייתה גלישה, הסימן של התוצאה הפוך."],
            lambda q, b: ((7 + b) & 15, 0xF))]))
