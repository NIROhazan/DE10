# -*- coding: utf-8 -*-
# Week 10 in the lecturer's template, part b (2026-12-18): topic 2, shifts, multiply and divide. Instructor only.
# See tpl_w10_a.py. These replace the questions of the same name in gen_w10.py, whose LEDs showed the answer.
import sys
sys.path.insert(0, "C:/DE10/solutions/week9/class_exercise")
from tpl_w9 import tq, balanced, HEXDIG, UPONE

def sv(x, n=4):
    return x - (1 << n) if x >> (n - 1) & 1 else x
def sll(a, k):
    return (a << k) & 15
def srl(a, k):
    return a >> k
def sra(a, k):
    return (sv(a) >> k) & 15
def ror(a, k):
    return ((a >> k) | (a << (4 - k))) & 15
def rol(a, k):
    return ((a << k) | (a >> (4 - k))) & 15

PRESS = ["לחצו לבדיקה על הכפתור:", "KEY0"]
SIGNED1 = "מספר עם סימן (סיינד) של 4 ביטים: הספרות 8 ומעלה בתצוגה הן מספרים שליליים:"
SIGNED2 = "8 = -8   9 = -7   A = -6   b = -5   C = -4   d = -3   E = -2   F = -1"
BIN8 = ["התוצאה 8 ביטים:", "128 = SW7   64 = SW6   32 = SW5   16 = SW4   8 = SW3   4 = SW2   2 = SW1   1 = SW0"]
QS = []

# Q18, slides 19-20: A and shamt on the display; A >> shamt, A >>> shamt, A << shamt (half the A's start with 1)
VSH = balanced([(a, k) for a in range(1, 16) for k in (1, 2, 3)], lambda p: (p[0] >> 3, p[1]), 45, 1018)
QS.append(tq("SHIFTEX", "ההזזות משקופיות 19-20", VSH, n=2, data=lambda p, k, x: list(p),
    reveal={1: ([0], 0, 4, "hex"), 2: ([1], 0, 4, "hex"), 3: ([2], 0, 4, "hex")},
    describe=lambda p: f"A {p[0]:04b} shamt {p[1]}: >> {srl(*p):04b} >>> {sra(*p):04b} << {sll(*p):04b}",
    B=["display:   HEX5 = A     HEX4 = shamt", "answer:   SW3..SW0 (A >> shamt, then A >>> shamt, then A << shamt)",
       "after a right answer:   HEX0 = A >> shamt     HEX1 = A >>> shamt     HEX2 = A << shamt", "no input switches, the LEDs are off"],
    steps=[(["@G", "שקף 19: הזזה (שיפט) לוגית ימינה מזיזה את הביטים ימינה, ונכנסים 0 משמאל:", "11001 >> 2 = 00110",
             "בתצוגה מספר של 4 ביטים ובכמה מקומות להזיז:", "HEX5 = A     HEX4 = shamt", "הספרות בתצוגה בבסיס 16:", HEXDIG,
             "@Q", "חשבו את התוצאה, 4 ביטים:", "A >> shamt",
             "@A", "שימו את התוצאה בבינארי במתגים:", "SW3 SW2 SW1 SW0 = A >> shamt", UPONE] + PRESS +
            ["אחרי תשובה נכונה תראו אותה ב-", "HEX0",
             "@H", "רמז: כתבו את המספר בבינארי. הביטים מימין נופלים החוצה, ומשמאל נכנסים אפסים."],
            lambda q, p: (srl(*p), 0xF)),
           (["@G", "שקף 19: הזזה (שיפט) אריתמטית ימינה מעתיקה משמאל את ביט הסימן:", "11001 >>> 2 = 11110",
             "אותו מספר ואותה הזזה:", "HEX5 = A     HEX4 = shamt",
             "@Q", "חשבו את התוצאה, 4 ביטים:", "A >>> shamt",
             "@A", "שימו אותה במתגים, במקום התשובה הקודמת:", "SW3 SW2 SW1 SW0 = A >>> shamt", UPONE] + PRESS +
            ["אחרי תשובה נכונה תראו אותה ב-", "HEX1",
             "@H", "רמז: אם הביט השמאלי של המספר הוא 0, יוצא כמו ההזזה הלוגית. אם הוא 1, נכנסים אחדים משמאל."],
            lambda q, p: (sra(*p), 0xF)),
           (["@G", "שקף 19: הזזה (שיפט) שמאלה מזיזה את הביטים שמאלה, ונכנסים 0 מימין:", "11001 << 2 = 00100",
             "אותו מספר ואותה הזזה:", "HEX5 = A     HEX4 = shamt",
             "@Q", "חשבו את התוצאה, 4 ביטים:", "A << shamt",
             "@A", "שימו אותה במתגים, במקום התשובה הקודמת:", "SW3 SW2 SW1 SW0 = A << shamt", UPONE] + PRESS +
            ["אחרי תשובה נכונה תראו אותה ב-", "HEX2",
             "@H", "רמז: הביטים משמאל נופלים החוצה, נשארים רק 4 ביטים."],
            lambda q, p: (sll(*p), 0xF))]))

# Q19, slides 22-23: the 4 x 4 multiplier; how many partial products are not 0, then P (8 bits)
VMU = balanced([(a, b) for a in range(1, 16) for b in range(1, 16)], lambda p: bin(p[1]).count("1"), 200, 1019)
QS.append(tq("MULEX", "המכפל משקופיות 22-23", VMU, n=2, data=lambda p, k, x: list(p),
    reveal={1: ([0], 0, 4, "hex"), 2: ([2, 1], 0, 8, "hex")},
    describe=lambda p: f"{p[0]:04b} x {p[1]:04b}: {bin(p[1]).count('1')} partial, P {p[0] * p[1]:08b}",
    B=["display:   HEX5 = A     HEX4 = B", "answer:   SW3..SW0 (how many partial products are not 0), then P = SW7..SW0",
       "after a right answer:   HEX0 = the count     HEX2 HEX1 = P (hex)", "no input switches, the LEDs are off"],
    steps=[(["@G", "שקף 22: מכפל (מולטיפלייר) של 4 על 4 ביטים. לכל ביט של המספר השני יש מכפלה חלקית (פרשל פרודקט):",
             "המספר הראשון מוזז לפי מקום הביט אם הביט 1, ואפס אם הביט 0.", "0101 x 0111 = 0101 + 01010 + 010100 + 0000000",
             "HEX5 = A     HEX4 = B", "הספרות בתצוגה בבסיס 16:", HEXDIG,
             "@Q", "כמה מכפלות חלקיות (פרשל פרודקטס) אינן אפס?",
             "@A", "שימו את המספר בבינארי במתגים:", "SW3 SW2 SW1 SW0", UPONE] + PRESS +
            ["אחרי תשובה נכונה תראו אותו ב-", "HEX0",
             "@H", "רמז: כתבו את המספר השני בבינארי וספרו את האחדים."],
            lambda q, p: (bin(p[1]).count("1"), 0xF)),
           (["@G", "אותם שני מספרים:", "HEX5 = A     HEX4 = B", "המכפלה (פרודקט) היא סכום המכפלות החלקיות, 8 ביטים:", "P = A x B",
             "@Q", "חשבו את המכפלה (פרודקט).",
             "@A", "שימו אותה בבינארי במתגים:"] + BIN8 + [UPONE] + PRESS +
            ["אחרי תשובה נכונה תראו אותה ב-", "HEX2 HEX1 = P",
             "@H", "רמז: אפשר לחשב בעשרוני ולהמיר לבינארי, או לחבר את המכפלות החלקיות בבינארי."],
            lambda q, p: (p[0] * p[1], 0xFF))]))

# Q20, slides 25-27: the divider; A / B: the quotient Q, then the remainder R
VDV = balanced([(a, b) for a in range(16) for b in range(2, 16)], lambda p: (p[0] // p[1] > 1, p[0] % p[1] > 0), 200, 1020)
QS.append(tq("DIVEX", "המחלק משקופיות 25-27", VDV, n=2, data=lambda p, k, x: list(p),
    reveal={1: ([0], 0, 4, "hex"), 2: ([1], 0, 4, "hex")},
    describe=lambda p: f"{p[0]:04b} / {p[1]:04b} = {p[0] // p[1]:04b} R {p[0] % p[1]:04b}",
    B=["display:   HEX5 = A     HEX4 = B", "answer:   SW3..SW0 (Q, then R)",
       "after a right answer:   HEX0 = Q     HEX1 = R", "no input switches, the LEDs are off"],
    steps=[(["@G", "שקף 25: מחלק (דיוויידר) של 4 ביטים. הדוגמה:", "1101 / 0010 = 0110, שארית 1",
             "A = B x Q + R,   R < B", "HEX5 = A     HEX4 = B", "הספרות בתצוגה בבסיס 16:", HEXDIG,
             "@Q", "חשבו את המנה (קוושנט):", "Q = A / B",
             "@A", "שימו אותה בבינארי במתגים:", "SW3 SW2 SW1 SW0 = Q", UPONE] + PRESS +
            ["אחרי תשובה נכונה תראו אותה ב-", "HEX0 = Q",
             "@H", "רמז: כמה פעמים נכנס המספר השני בראשון? אפשר לחשב בעשרוני."],
            lambda q, p: (p[0] // p[1], 0xF)),
           (["@G", "אותם שני מספרים. המנה (קוושנט) שחישבתם מוצגת ב-", "HEX0 = Q",
             "@Q", "חשבו את השארית (רמיינדר):", "R = ?",
             "@A", "שימו אותה במתגים, במקום התשובה הקודמת:", "SW3 SW2 SW1 SW0 = R", UPONE] + PRESS +
            ["אחרי תשובה נכונה תראו אותה ב-", "HEX1 = R",
             "@H", "רמז:", "R = A - B x Q"],
            lambda q, p: (p[0] % p[1], 0xF))]))

# Q21, slide 19: the rotator; A ROR shamt, then A ROL shamt
VRO = balanced([(a, k) for a in range(1, 15) for k in (1, 2, 3) if ror(a, k) != a], lambda p: p[1], 42, 1021)
QS.append(tq("ROTEX", "המסובב משקופית 19", VRO, n=2, data=lambda p, k, x: list(p),
    reveal={1: ([0], 0, 4, "hex"), 2: ([1], 0, 4, "hex")},
    describe=lambda p: f"A {p[0]:04b} shamt {p[1]}: ROR {ror(*p):04b} ROL {rol(*p):04b}",
    B=["display:   HEX5 = A     HEX4 = shamt", "answer:   SW3..SW0 (A ROR shamt, then A ROL shamt)",
       "after a right answer:   HEX0 = ROR     HEX1 = ROL", "no input switches, the LEDs are off"],
    steps=[(["@G", "שקף 19: סיבוב (רוטייט) ימינה. הביטים שיוצאים מימין נכנסים משמאל:", "11001 ROR 2 = 01110",
             "HEX5 = A     HEX4 = shamt", "הספרות בתצוגה בבסיס 16:", HEXDIG,
             "@Q", "חשבו את התוצאה, 4 ביטים:", "A ROR shamt",
             "@A", "שימו את התוצאה בבינארי במתגים:", "SW3 SW2 SW1 SW0", UPONE] + PRESS +
            ["אחרי תשובה נכונה תראו אותה ב-", "HEX0",
             "@H", "רמז: כתבו את המספר בבינארי. העבירו ביטים מצד ימין לצד שמאל, כמספר המקומות שבתצוגה."],
            lambda q, p: (ror(*p), 0xF)),
           (["@G", "סיבוב (רוטייט) שמאלה: הביטים שיוצאים משמאל נכנסים מימין.", "11001 ROL 2 = 00111",
             "אותו מספר ואותה הזזה:", "HEX5 = A     HEX4 = shamt",
             "@Q", "חשבו את התוצאה, 4 ביטים:", "A ROL shamt",
             "@A", "שימו אותה במתגים, במקום התשובה הקודמת:", "SW3 SW2 SW1 SW0", UPONE] + PRESS +
            ["אחרי תשובה נכונה תראו אותה ב-", "HEX1",
             "@H", "רמז: העבירו ביטים מצד שמאל לצד ימין, כמספר המקומות שבתצוגה."],
            lambda q, p: (rol(*p), 0xF))]))

# Q22, slide 21: shift left as multiply by 2^shamt, 8 bits
VSM = balanced([(a, k) for a in range(1, 16) for k in (1, 2, 3, 4)], lambda p: p[1], 60, 1022)
QS.append(tq("SHMULEX", "הזזה שמאלה ככפל", VSM, n=2, data=lambda p, k, x: list(p),
    reveal={1: ([1, 0], 0, 8, "hex")},
    describe=lambda p: f"{p[0]:04b} << {p[1]} = {p[0] << p[1]:08b} ({p[0]} x {1 << p[1]})",
    B=["display:   HEX5 = A     HEX4 = shamt", "answer:   Y = A << shamt = SW7..SW0",
       "after a right answer:   HEX1 HEX0 = Y (hex)", "no input switches, the LEDs are off"],
    steps=[(["@G", "שקף 21: הזזה (שיפט) שמאלה היא כפל: כל מקום מכפיל ב-2.", "00001 << 3 = 01000     (1 x 8 = 8)",
             "בתצוגה מספר של 4 ביטים ובכמה מקומות להזיז. התוצאה ב-8 ביטים, אז שום ביט לא נופל:", "HEX5 = A     HEX4 = shamt",
             "הספרות בתצוגה בבסיס 16:", HEXDIG,
             "@Q", "חשבו את התוצאה:", "Y = A << shamt",
             "@A", "שימו את התוצאה בבינארי במתגים:"] + BIN8 + [UPONE] + PRESS +
            ["אחרי תשובה נכונה תראו אותה ב-", "HEX1 HEX0 = Y",
             "@H", "רמז: הוסיפו אפסים מימין למספר בבינארי, כמספר המקומות. בדיקה בעשרוני: כפול 2, 4, 8 או 16."],
            lambda q, p: (p[0] << p[1], 0xFF))]))

# Q23, slide 21: arithmetic shift right as divide of a negative number; >>>, then >> for contrast
VSA = balanced([(a, k) for a in range(8, 16) for k in (1, 2)], lambda p: p[1], 16, 1023)
QS.append(tq("SRAEX", "הזזה אריתמטית ימינה כחילוק", VSA, n=2, data=lambda p, k, x: list(p),
    reveal={1: ([0], 0, 4, "hex"), 2: ([1], 0, 4, "hex")},
    describe=lambda p: f"{p[0]:04b} ({sv(p[0])}) >>> {p[1]} = {sra(*p):04b} ({sv(sra(*p))}), >> {srl(*p):04b}",
    B=["display:   HEX5 = A (signed, negative)     HEX4 = shamt", "answer:   SW3..SW0 (A >>> shamt, then A >> shamt)",
       "after a right answer:   HEX0 = A >>> shamt     HEX1 = A >> shamt", "no input switches, the LEDs are off"],
    steps=[(["@G", "שקף 21: הזזה (שיפט) אריתמטית ימינה היא חילוק: כל מקום מחלק ב-2, גם מספר שלילי.",
             "10000 >>> 2 = 11100     (-16 / 4 = -4)", "בתצוגה מספר שלילי של 4 ביטים:", "HEX5 = A     HEX4 = shamt", SIGNED1, SIGNED2,
             "@Q", "חשבו את התוצאה, 4 ביטים:", "A >>> shamt",
             "@A", "שימו את התוצאה בבינארי במתגים:", "SW3 SW2 SW1 SW0", UPONE] + PRESS +
            ["אחרי תשובה נכונה תראו אותה ב-", "HEX0",
             "@H", "רמז: הביט השמאלי של המספר הוא 1, אז משמאל נכנסים אחדים. בדיקה: חלקו ב-2 או ב-4 ועגלו כלפי מטה."],
            lambda q, p: (sra(*p), 0xF)),
           (["@G", "אותו מספר. עכשיו הזזה (שיפט) לוגית ימינה: משמאל נכנסים אפסים.", "HEX5 = A     HEX4 = shamt",
             "@Q", "חשבו את התוצאה. האם זה עדיין חילוק של המספר השלילי?", "A >> shamt",
             "@A", "שימו את התוצאה במתגים, במקום התשובה הקודמת:", "SW3 SW2 SW1 SW0", UPONE] + PRESS +
            ["אחרי תשובה נכונה תראו אותה ב-", "HEX1",
             "@H", "רמז: אותה הזזה, אבל משמאל נכנס 0. התוצאה חיובית."],
            lambda q, p: (srl(*p), 0xF))]))

# Q24, slides 22-23: the multiplier with a 2-bit B (2 or 3): the partial products and P (6 bits)
VMP = balanced([(a, b) for a in range(1, 16) for b in (2, 3)], lambda p: p[1], 30, 1024)
QS.append(tq("MULPPEX", "מכפלות חלקיות בלוח", VMP, n=2, data=lambda p, k, x: list(p),
    reveal={1: ([1, 0], 0, 6, "hex")},
    describe=lambda p: f"{p[0]:04b} x {p[1]:02b} = {p[0] * p[1]:06b}",
    B=["display:   HEX5 = A     HEX4 = B (2 bits: 2 or 3)", "answer:   P = SW5..SW0",
       "after a right answer:   HEX1 HEX0 = P (hex)", "no input switches, the LEDs are off"],
    steps=[(["@G", "שקפים 22-23: מכפל (מולטיפלייר). לכל ביט 1 של המספר השני יש מכפלה חלקית (פרשל פרודקט): המספר הראשון, מוזז לפי מקום הביט.",
             "B = 10:   P = A << 1", "B = 11:   P = A + (A << 1)", "HEX5 = A     HEX4 = B", "הספרות בתצוגה בבסיס 16:", HEXDIG,
             "@Q", "חשבו את המכפלה (פרודקט), 6 ביטים:", "P = A x B",
             "@A", "שימו אותה בבינארי במתגים:",
             "32 = SW5   16 = SW4   8 = SW3   4 = SW2   2 = SW1   1 = SW0", UPONE] + PRESS +
            ["אחרי תשובה נכונה תראו אותה ב-", "HEX1 HEX0 = P",
             "@H", "רמז: כתבו את המכפלות החלקיות זו מתחת לזו וחברו בבינארי. בדיקה: כפלו בעשרוני."],
            lambda q, p: (p[0] * p[1], 0x3F))]))
