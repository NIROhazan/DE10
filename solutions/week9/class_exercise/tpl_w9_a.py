# -*- coding: utf-8 -*-
# Week 9 in the lecturer's template, part a (2026-12-15): Q01, Q02, Q04..Q15. Instructor only.
# See tpl_w9.py for tq() and the template; gen_w9.py swaps these in by name (W9_PARTS).
import itertools
from tpl_w9 import tq, balanced, HEXDIG, UPONE

QS = []
PERM4 = list(itertools.permutations(range(4)))

# Q01, slide 5: the half adder; A B on the display; S, then Cout (row 11 twice as often: the only row with a carry)
VHT = [(0, 0), (0, 1), (1, 0), (1, 1), (1, 1), (1, 1)]
QS.append(tq("HATABLE", "חצי המחבר מהשקף", VHT, n=2, data=lambda p, k, x: list(p),
    reveal={1: ([0], 0, 1, "hex"), 2: ([1], 4, 1, "hex")},
    describe=lambda p: f"A B = {p[0]}{p[1]}: S {p[0] ^ p[1]} Cout {p[0] & p[1]}",
    B=["display:   HEX5 = A     HEX4 = B", "answer:   S = SW0, then Cout = SW4",
       "after a right answer:   HEX0 = S     HEX1 = Cout", "no input switches, the LEDs are off"],
    steps=[(["@G", "נתון חצי מחבר (האף אדר) לפי הנוסחאות הבאות:", "S = A ^ B", "Cout = AB",
             "בתצוגה הכניסות למעגל, כל כניסה ביט אחד, 0 או 1:", "HEX5 = A     HEX4 = B",
             "@Q", "חשבו את הסכום (סאם) שיוצא מהמעגל:", "S = ?",
             "@A", "שימו את התוצאה במתג:", "SW0 = S", UPONE, "לחצו לבדיקה על הכפתור:", "KEY0",
             "אחרי תשובה נכונה תראו את הסכום שחישבתם ב-", "HEX0 = S",
             "@H", "רמז: הסכום (סאם) הוא שער קסור (אקס-אור גייט): יוצא 1 כשבדיוק כניסה אחת היא 1."],
            lambda q, p: (p[0] ^ p[1], 0x1)),
           (["@G", "נתון אותו חצי מחבר (האף אדר), עם אותן כניסות:", "Cout = AB", "HEX5 = A     HEX4 = B",
             "הסכום (סאם) שחישבתם מוצג ב-", "HEX0 = S",
             "@Q", "חשבו את הנשא (קארי) שיוצא מהמעגל:", "Cout = ?",
             "@A", "שימו את התוצאה במתג:", "SW4 = Cout", UPONE, "לחצו לבדיקה על הכפתור:", "KEY0",
             "אחרי תשובה נכונה תראו את הנשא שחישבתם ב-", "HEX1 = Cout",
             "@H", "רמז: הנשא (קארי) הוא שער וגם (אנד גייט): יוצא 1 רק כששתי הכניסות הן 1."],
            lambda q, p: ((p[0] & p[1]) << 4, 0x10))]))

# Q02, slide 5: the full adder; A B Cin on the display; S, then Cout
VFT = list(itertools.product(range(2), repeat=3))
QS.append(tq("FATABLE", "המחבר המלא מהשקף", VFT, n=3, data=lambda p, k, x: list(p),
    reveal={1: ([0], 0, 1, "hex"), 2: ([1], 4, 1, "hex")},
    describe=lambda p: f"A B Cin = {p[0]}{p[1]}{p[2]}: S {sum(p) & 1} Cout {sum(p) >> 1}",
    B=["display:   HEX5 = A     HEX4 = B     HEX3 = Cin", "answer:   S = SW0, then Cout = SW4",
       "after a right answer:   HEX0 = S     HEX1 = Cout", "no input switches, the LEDs are off"],
    steps=[(["@G", "נתון מחבר מלא (פול אדר) לפי הנוסחאות הבאות:", "S = A ^ B ^ Cin", "Cout = AB + ACin + BCin",
             "בתצוגה הכניסות למעגל, כל כניסה ביט אחד, 0 או 1:", "HEX5 = A     HEX4 = B     HEX3 = Cin",
             "@Q", "חשבו את הסכום (סאם) שיוצא מהמעגל:", "S = ?",
             "@A", "שימו את התוצאה במתג:", "SW0 = S", UPONE, "לחצו לבדיקה על הכפתור:", "KEY0",
             "אחרי תשובה נכונה תראו את הסכום שחישבתם ב-", "HEX0 = S",
             "@H", "רמז: הסכום (סאם) הוא 1 כשמספר הכניסות שהן 1 הוא אי-זוגי."],
            lambda q, p: (sum(p) & 1, 0x1)),
           (["@G", "נתון אותו מחבר מלא (פול אדר), עם אותן כניסות:", "Cout = AB + ACin + BCin",
             "HEX5 = A     HEX4 = B     HEX3 = Cin", "הסכום (סאם) שחישבתם מוצג ב-", "HEX0 = S",
             "@Q", "חשבו את הנשא (קארי) שיוצא מהמעגל:", "Cout = ?",
             "@A", "שימו את התוצאה במתג:", "SW4 = Cout", UPONE, "לחצו לבדיקה על הכפתור:", "KEY0",
             "אחרי תשובה נכונה תראו את הנשא שחישבתם ב-", "HEX1 = Cout",
             "@H", "רמז: הנשא (קארי) הוא 1 כששתיים או יותר מהכניסות הן 1."],
            lambda q, p: ((sum(p) >> 1) << 4, 0x10))]))

# Q04, slide 5: the half adder; an output pair Cout S on the display (another pair in step 2): how many rows give it
HAN = [1, 2, 1, 0]				# how many rows give Cout S = 00, 01, 10, 11 (11: no row)
VHR = [(x, y) for x in range(4) for y in range(4) if x != y]
QS.append(tq("HAROWS", "חצי המחבר: כמה שורות", VHR, n=2, bystep=True,
    data=lambda p, k, x: [p[k - 1] >> 1, p[k - 1] & 1],
    reveal={1: ([0], 0, 2, "hex"), 2: ([1], 2, 2, "hex")},
    describe=lambda p: f"Cout S = {p[0]:02b} ({HAN[p[0]]} rows), then {p[1]:02b} ({HAN[p[1]]} rows)",
    B=["display:   HEX5 = Cout     HEX4 = S (pair 1 in step 1, pair 2 in step 2)", "answer:   SW1 SW0, then SW3 SW2",
       "after a right answer:   HEX0 = rows of pair 1     HEX1 = rows of pair 2", "no input switches, the LEDs are off"],
    steps=[(["@G", "נתון חצי מחבר (האף אדר) לפי הנוסחאות הבאות:", "S = A ^ B", "Cout = AB",
             "בתצוגה זוג ערכים של היציאות, כל אחד ביט אחד:", "HEX5 = Cout     HEX4 = S",
             "@Q", "בכמה שורות של טבלת האמת (טרות' טייבל) שתי היציאות שוות בדיוק לזוג שבתצוגה?",
             "A B = 00, 01, 10, 11",
             "@A", "שימו את מספר השורות בבינארי במתגים:", "SW1 SW0", "מתג למעלה הוא 1.", "לחצו לבדיקה על הכפתור:",
             "KEY0", "אחרי תשובה נכונה תראו את מספר השורות ב-", "HEX0",
             "@H", "רמז: כתבו את ארבע השורות של טבלת האמת (טרות' טייבל), וסמנו את השורות שבהן שתי היציאות שוות לזוג."],
            lambda q, p: (HAN[p[0]], 0x3)),
           (["@G", "נתון אותו חצי מחבר (האף אדר). בתצוגה עכשיו זוג אחר של ערכי היציאות:", "HEX5 = Cout     HEX4 = S",
             "מספר השורות של הזוג הקודם מוצג ב-", "HEX0",
             "@Q", "בכמה שורות של טבלת האמת (טרות' טייבל) שתי היציאות שוות בדיוק לזוג החדש?", "A B = 00, 01, 10, 11",
             "@A", "שימו את מספר השורות בבינארי במתגים:", "SW3 SW2", "מתג למעלה הוא 1.", "לחצו לבדיקה על הכפתור:",
             "KEY0", "אחרי תשובה נכונה תראו את מספר השורות ב-", "HEX1",
             "@H", "רמז: השתמשו באותה טבלת אמת (טרות' טייבל) שכתבתם בשלב הקודם."],
            lambda q, p: (HAN[p[1]] << 2, 0xC))]))

# Q05, slide 5: the full adder counts the ones; an output pair Cout S on the display: how many rows, the smallest row
FAN = [1, 3, 3, 1]				# rows with Cout S = 00, 01, 10, 11 (0, 1, 2, 3 ones)
FAMIN = [0b000, 0b001, 0b011, 0b111]		# the smallest row A B Cin with that many ones
QS.append(tq("FACOUNT", "המחבר המלא סופר אחדות", list(range(4)), n=2, data=lambda p, k, x: [p >> 1, p & 1],
    reveal={1: ([0], 0, 2, "hex"), 2: ([1], 2, 3, "hex")},
    describe=lambda p: f"Cout S = {p:02b}: {FAN[p]} rows, the smallest {FAMIN[p]:03b}",
    B=["display:   HEX5 = Cout     HEX4 = S", "answer:   SW1 SW0 = rows, then SW4 SW3 SW2 = A B Cin",
       "after a right answer:   HEX0 = rows     HEX1 = the smallest row", "no input switches, the LEDs are off"],
    steps=[(["@G", "נתון מחבר מלא (פול אדר) לפי הנוסחאות הבאות:", "S = A ^ B ^ Cin", "Cout = AB + ACin + BCin",
             "בתצוגה זוג ערכים של היציאות, כל אחד ביט אחד:", "HEX5 = Cout     HEX4 = S",
             "@Q", "בכמה שורות מתוך 8 השורות של טבלת האמת (טרות' טייבל) שתי היציאות שוות בדיוק לזוג שבתצוגה?",
             "@A", "שימו את מספר השורות בבינארי במתגים:", "SW1 SW0", "מתג למעלה הוא 1.", "לחצו לבדיקה על הכפתור:",
             "KEY0", "אחרי תשובה נכונה תראו את מספר השורות ב-", "HEX0",
             "@H", "רמז: הנשא (קארי) והסכום (סאם) יחד הם מספר בינארי של 2 ביטים, ששווה למספר הכניסות שהן 1:",
             "2 Cout + S = A + B + Cin"],
            lambda q, p: (FAN[p], 0x3)),
           (["@G", "נתון אותו מחבר מלא (פול אדר), ואותו זוג יציאות:", "HEX5 = Cout     HEX4 = S",
             "מספר השורות שחישבתם מוצג ב-", "HEX0",
             "@Q", "מבין השורות האלה, מצאו את השורה הקטנה ביותר, כשקוראים אותה כמספר בינארי של 3 ביטים:",
             "A B Cin = ?",
             "@A", "שימו את השורה במתגים:", "SW4 = A     SW3 = B     SW2 = Cin", UPONE, "לחצו לבדיקה על הכפתור:",
             "KEY0", "אחרי תשובה נכונה תראו את השורה כמספר ב-", "HEX1 = A B Cin",
             "@H", "רמז: בשורה הקטנה ביותר האחדות נמצאות הכי ימינה שאפשר."],
            lambda q, p: (FAMIN[p] << 2, 0x1C))]))

# Q06, slide 8: the ripple chain; B on the display; the smallest A with a carry out, Cin = 0, then Cin = 1
# (B = 15 left out: its step-2 answer would be 0000, all the switches down)
QS.append(tq("RIPPLECIN", "נשא הכניסה של שרשרת האדווה", list(range(1, 15)), n=1, data=lambda b, k, x: [b],
    reveal={1: ([0], 0, 4, "hex"), 2: ([1], 4, 4, "hex")},
    describe=lambda b: f"B = {b}: the smallest A {16 - b} (Cin 0), {15 - b} (Cin 1)",
    B=["display:   HEX5 = B", "answer:   SW3..SW0 = the smallest A (Cin = 0), then SW7..SW4 (Cin = 1)",
       "after a right answer:   HEX0 = A (Cin = 0)     HEX1 = A (Cin = 1)", "no input switches, the LEDs are off"],
    steps=[(["@G", "נתון מחבר אדווה (ריפל קארי אדר) של 4 ביטים, בלי נשא כניסה (קארי אין):", "Cin = 0", "S = A + B",
             "בתצוגה המספר השני, 4 ביטים בבסיס 16 (הקסדצימלי):", "HEX5 = B", "הספרות בתצוגה בבסיס 16:", HEXDIG,
             "@Q", "מצאו את המספר הקטן ביותר שנותן נשא יציאה (קארי אאוט):", "the smallest A with Cout = 1",
             "@A", "שימו את המספר בבינארי במתגים:", "SW3 SW2 SW1 SW0 = A3 A2 A1 A0", UPONE, "לחצו לבדיקה על הכפתור:",
             "KEY0", "אחרי תשובה נכונה תראו את המספר שמצאתם ב-", "HEX0 = A",
             "@H", "רמז: יש נשא יציאה (קארי אאוט) כשהסכום המלא הוא 16 או יותר:", "A + B + Cin >= 16"],
            lambda q, b: (16 - b, 0xF)),
           (["@G", "נתון אותו מחבר אדווה (ריפל קארי אדר), אבל עכשיו נשא הכניסה (קארי אין) הוא 1:", "Cin = 1",
             "S = A + B + Cin", "HEX5 = B", "הספרות בתצוגה בבסיס 16:", HEXDIG, "המספר שמצאתם בשלב הקודם מוצג ב-",
             "HEX0",
             "@Q", "מצאו שוב את המספר הקטן ביותר שנותן נשא יציאה (קארי אאוט):", "the smallest A with Cout = 1",
             "@A", "שימו את המספר בבינארי במתגים:", "SW7 SW6 SW5 SW4 = A3 A2 A1 A0", UPONE, "לחצו לבדיקה על הכפתור:",
             "KEY0", "אחרי תשובה נכונה תראו את המספר שמצאתם ב-", "HEX1 = A",
             "@H", "רמז: נשא הכניסה (קארי אין) מוסיף 1 לסכום המלא:", "A + B + Cin >= 16"],
            lambda q, b: ((15 - b) << 4, 0xF0))]))

# Q07, slide 8: the carry out of every full adder in the chain, Cin = 0
def carries(a, b, c=0):
    return sum((((a & ((2 << i) - 1)) + (b & ((2 << i) - 1)) + c) >> (i + 1) & 1) << i for i in range(4))
VRC = balanced([(a, b) for a in range(16) for b in range(16)], lambda p: carries(*p), 200, 86)
QS.append(tq("RIPPLEC", "הנשא עובר בשרשרת", VRC, n=2, data=lambda p, k, x: list(p),
    reveal={1: ([0], 0, 4, "hex")},
    describe=lambda p: f"{p[0]} + {p[1]}: carries {carries(*p):04b}",
    B=["display:   HEX5 = A     HEX4 = B", "answer:   SW3..SW0 = C3..C0",
       "after a right answer:   HEX0 = C3 C2 C1 C0", "no input switches, the LEDs are off"],
    steps=[(["@G",
             "נתון מחבר אדווה (ריפל קארי אדר) של 4 ביטים: שרשרת של 4 מחברים מלאים (פול אדר), בלי נשא כניסה (קארי אין):",
             "Cin = 0", "הנשא (קארי) שיוצא מכל מחבר מלא נכנס למחבר שמשמאלו. המחברים ממוספרים מימין, והימני הוא 0:",
             "Ci = the carry out of full adder i     C3 = Cout",
             "בתצוגה הכניסות למעגל, שני מספרים של 4 ביטים בבסיס 16 (הקסדצימלי):", "HEX5 = A     HEX4 = B",
             "הספרות בתצוגה בבסיס 16:", HEXDIG,
             "@Q", "חשבו את הנשא (קארי) שיוצא מכל אחד מארבעת המחברים המלאים (פול אדר):", "C3 C2 C1 C0 = ?",
             "@A", "שימו את הנשאים במתגים:", "SW3 SW2 SW1 SW0 = C3 C2 C1 C0", UPONE, "לחצו לבדיקה על הכפתור:", "KEY0",
             "אחרי תשובה נכונה תראו את ארבעת הנשאים כספרה בבסיס 16 ב-", "HEX0 = C3 C2 C1 C0",
             "@H",
             "רמז: כתבו את שני המספרים בבינארי, חברו עמודה אחרי עמודה מימין, ורשמו את הנשא (קארי) שיוצא מכל עמודה."],
            lambda q, p: (carries(*p), 0xF))]))

# Q08: a half adder among 4 lamps (S, Cout, OR, XNOR in a hidden order): which lamp is S, which is Cout
HAF = [lambda a, b: a ^ b, lambda a, b: a & b, lambda a, b: a | b, lambda a, b: 1 - (a ^ b)]	# S, Cout, OR, XNOR
QS.append(tq("HALFADD", "חצי מחבר", PERM4, inputs=[9, 8], nleds=4,
    leds=lambda p, k, x: [HAF[p[i]](x >> 1, x & 1) for i in range(4)],
    reveal={1: ([0], 0, 2, "hex"), 2: ([1], 2, 2, "hex")},
    describe=lambda p: " ".join(f"LEDR{i}={['S', 'Cout', 'OR', 'XNOR'][p[i]]}" for i in range(4)),
    B=["switches:   A = SW9     B = SW8", "lamps:   LEDR3..LEDR0 = S, Cout, OR, XNOR in a hidden order",
       "answer:   SW1 SW0 = the S lamp, then SW3 SW2 = the Cout lamp", "after a right answer:   HEX0 = the S lamp     HEX1 = the Cout lamp"],
    steps=[(["@G", "בלוח חצי מחבר (האף אדר) לפי הנוסחאות הבאות:", "S = A ^ B", "Cout = AB",
             "ארבע נורות: אחת הסכום (סאם), אחת הנשא (קארי), ושתיים הן שערים (גייטס) אחרים של אותן כניסות:",
             "LEDR3 LEDR2 LEDR1 LEDR0", "את הכניסות אתם בוחרים במתגים:", "A = SW9     B = SW8",
             "@Q", "נסו צירופי כניסות, וקבעו איזו נורה היא הסכום (סאם):", "S = LEDR ?",
             "@A", "שימו את מספר הנורה בבינארי במתגים:", "SW1 SW0",
             "LEDR0 = 00     LEDR1 = 01     LEDR2 = 10     LEDR3 = 11", "לחצו לבדיקה על הכפתור:", "KEY0",
             "אחרי תשובה נכונה תראו את מספר הנורה ב-", "HEX0",
             "@H", "רמז: נסו את כל ארבעת הצירופים, וכתבו לכל נורה את טבלת האמת (טרות' טייבל) שלה."],
            lambda q, p: (p.index(0), 0x3)),
           (["@G", "אותו חצי מחבר (האף אדר), אותן נורות:", "LEDR3 LEDR2 LEDR1 LEDR0", "A = SW9     B = SW8",
             "מספר נורת הסכום (סאם) מוצג ב-", "HEX0",
             "@Q", "קבעו איזו נורה היא הנשא (קארי):", "Cout = LEDR ?",
             "@A", "שימו את מספר הנורה בבינארי במתגים:", "SW3 SW2",
             "LEDR0 = 00     LEDR1 = 01     LEDR2 = 10     LEDR3 = 11", "לחצו לבדיקה על הכפתור:", "KEY0",
             "אחרי תשובה נכונה תראו את מספר הנורה ב-", "HEX1",
             "@H", "רמז: הנשא (קארי) של חצי מחבר דולק רק בשורה אחת של טבלת האמת (טרות' טייבל)."],
            lambda q, p: (p.index(1) << 2, 0xC))]))

# Q09: a full adder among 3 lamps (S, Cout, AB in a hidden order): which lamp is S, which is Cout
def fa_out(k, r):				# 0 = sum, 1 = cout, 2 = an extra: A AND B (a half adder's carry); r = A B Cin
    a, b, c = (r >> 2) & 1, (r >> 1) & 1, r & 1
    return [a ^ b ^ c, int(a + b + c >= 2), a & b][k]
QS.append(tq("FULLADD", "מחבר מלא", list(itertools.permutations(range(3))), inputs=[9, 8, 7], nleds=3,
    leds=lambda p, k, x: [fa_out(p[i], x) for i in range(3)],
    reveal={1: ([0], 0, 2, "hex"), 2: ([1], 2, 2, "hex")},
    describe=lambda p: " ".join(f"LEDR{i}={['S', 'Cout', 'AB'][p[i]]}" for i in range(3)),
    B=["switches:   A = SW9     B = SW8     Cin = SW7", "lamps:   LEDR2..LEDR0 = S, Cout, AB in a hidden order",
       "answer:   SW1 SW0 = the S lamp, then SW3 SW2 = the Cout lamp", "after a right answer:   HEX0 = the S lamp     HEX1 = the Cout lamp"],
    steps=[(["@G", "בלוח מחבר מלא (פול אדר) לפי הנוסחאות הבאות:", "S = A ^ B ^ Cin", "Cout = AB + ACin + BCin",
             "שלוש נורות: אחת הסכום (סאם), אחת הנשא (קארי), ואחת הנשא של חצי המחבר (האף אדר) הראשון:", "extra = AB",
             "LEDR2 LEDR1 LEDR0", "את הכניסות אתם בוחרים במתגים:", "A = SW9     B = SW8     Cin = SW7",
             "@Q", "נסו צירופי כניסות, וקבעו איזו נורה היא הסכום (סאם):", "S = LEDR ?",
             "@A", "שימו את מספר הנורה בבינארי במתגים:", "SW1 SW0", "LEDR0 = 00     LEDR1 = 01     LEDR2 = 10",
             "לחצו לבדיקה על הכפתור:", "KEY0", "אחרי תשובה נכונה תראו את מספר הנורה ב-", "HEX0",
             "@H", "רמז: הסכום (סאם) משתנה בכל פעם שמזיזים מתג אחד."],
            lambda q, p: (p.index(0), 0x3)),
           (["@G", "אותו מחבר מלא (פול אדר), אותן נורות:", "LEDR2 LEDR1 LEDR0", "A = SW9     B = SW8     Cin = SW7",
             "מספר נורת הסכום (סאם) מוצג ב-", "HEX0",
             "@Q", "קבעו איזו נורה היא הנשא (קארי) של המחבר המלא:", "Cout = LEDR ?",
             "@A", "שימו את מספר הנורה בבינארי במתגים:", "SW3 SW2", "LEDR0 = 00     LEDR1 = 01     LEDR2 = 10",
             "לחצו לבדיקה על הכפתור:", "KEY0", "אחרי תשובה נכונה תראו את מספר הנורה ב-", "HEX1",
             "@H",
             "רמז: הנשא (קארי) של המחבר המלא דולק כששתיים מהכניסות הן 1, גם כשאחת מהן היא נשא הכניסה (קארי אין)."],
            lambda q, p: (p.index(1) << 2, 0xC))]))

# Q10: a full adder whose Cin is tied to a hidden constant; S, Cout, NAND, NOR among 4 lamps: the S lamp, then Cin
def fc(p, x, k):				# k = 0 sum, 1 cout, 2 NAND(A, B), 3 NOR(A, B); x = A B
    a, b, c = (x >> 1) & 1, x & 1, p[1]
    return [a ^ b ^ c, int(a + b + c >= 2), 1 - (a & b), 1 - (a | b)][k]
QS.append(tq("FACIN", "מחבר מלא עם נשא כניסה קבוע", [(perm, c) for perm in PERM4 for c in range(2)], inputs=[9, 8], nleds=4,
    leds=lambda p, k, x: [fc(p, x, p[0][i]) for i in range(4)],
    reveal={1: ([0], 0, 2, "hex"), 2: ([1], 2, 1, "hex")},
    describe=lambda p: f"S on LEDR{p[0].index(0)}, Cout on LEDR{p[0].index(1)}, Cin tied to {p[1]}",
    B=["switches:   A = SW9     B = SW8     Cin = a hidden constant", "lamps:   LEDR3..LEDR0 = S, Cout, NAND, NOR in a hidden order",
       "answer:   SW1 SW0 = the S lamp, then SW2 = Cin", "after a right answer:   HEX0 = the S lamp     HEX1 = Cin"],
    steps=[(["@G", "בלוח מחבר מלא (פול אדר). נשא הכניסה (קארי אין) מחובר בפנים לקבוע (קונסטנט) מוסתר, 0 או 1:",
             "S = A ^ B ^ Cin", "Cout = AB + ACin + BCin",
             "ארבע נורות: אחת הסכום (סאם), אחת הנשא (קארי), ושתיים הן שערים (גייטס) אחרים של שתי הכניסות:",
             "LEDR3 LEDR2 LEDR1 LEDR0", "את הכניסות אתם בוחרים במתגים:", "A = SW9     B = SW8",
             "@Q", "נסו צירופי כניסות, וקבעו איזו נורה היא הסכום (סאם):", "S = LEDR ?",
             "@A", "שימו את מספר הנורה בבינארי במתגים:", "SW1 SW0",
             "LEDR0 = 00     LEDR1 = 01     LEDR2 = 10     LEDR3 = 11", "לחצו לבדיקה על הכפתור:", "KEY0",
             "אחרי תשובה נכונה תראו את מספר הנורה ב-", "HEX0",
             "@H", "רמז: הסכום (סאם) משתנה בכל פעם שמזיזים מתג אחד, לא משנה מה הקבוע (קונסטנט)."],
            lambda q, p: (p[0].index(0), 0x3)),
           (["@G", "אותו מחבר מלא (פול אדר), עם נשא כניסה (קארי אין) קבוע ומוסתר.", "A = SW9     B = SW8",
             "מספר נורת הסכום (סאם) מוצג ב-", "HEX0",
             "@Q", "מה הקבוע (קונסטנט) שמחובר לנשא הכניסה (קארי אין)?", "Cin = ?",
             "@A", "שימו אותו במתג:", "SW2 = Cin", UPONE, "לחצו לבדיקה על הכפתור:", "KEY0",
             "אחרי תשובה נכונה תראו אותו ב-", "HEX1 = Cin",
             "@H", "רמז: מה הסכום (סאם) כששתי הכניסות הן 0?"],
            lambda q, p: (p[1] << 2, 0x4))]))

# Q11: a full adder with a hidden inverter on one input; S, Cout, A AND B, A OR B among 4 lamps: the Cout lamp, the input
def inv_fa(p, x, kind):				# x = A B Cin; input p[1] (0 = A, 1 = B, 2 = Cin) is inverted
    if kind >= 2:				# kind 2 = A AND B, 3 = A OR B (the switches, no inverter)
        a, b = (x >> 2) & 1, (x >> 1) & 1
        return a & b if kind == 2 else a | b
    return fa_out(kind, x ^ (4 >> p[1]))
QS.append(tq("INVERTEDIN", "מחבר מלא עם מהפך מוסתר", [(perm, k) for perm in PERM4 for k in range(3)], inputs=[9, 8, 7], nleds=4,
    leds=lambda p, k, x: [inv_fa(p, x, p[0][i]) for i in range(4)],
    reveal={1: ([0], 0, 2, "hex"), 2: ([1], 2, 2, "hex")},
    describe=lambda p: f"S on LEDR{p[0].index(0)}, Cout on LEDR{p[0].index(1)}, input {['A', 'B', 'Cin'][p[1]]} inverted",
    B=["switches:   A = SW9     B = SW8     Cin = SW7", "lamps:   LEDR3..LEDR0 = S, Cout, A AND B, A OR B in a hidden order",
       "answer:   SW1 SW0 = the Cout lamp, then SW3 SW2 = the inverted input (A 0, B 1, Cin 2)",
       "after a right answer:   HEX0 = the Cout lamp     HEX1 = the input"],
    steps=[(["@G", "בלוח מחבר מלא (פול אדר), אבל אחת הכניסות עוברת קודם דרך מהפך (אינוורטר) מוסתר:", "S = A ^ B ^ Cin",
             "Cout = AB + ACin + BCin",
             "ארבע נורות: אחת הסכום (סאם), אחת הנשא (קארי), ושתיים הן שערים (גייטס) אחרים של שני המתגים השמאליים:",
             "LEDR3 LEDR2 LEDR1 LEDR0", "את הכניסות אתם בוחרים במתגים:", "A = SW9     B = SW8     Cin = SW7",
             "@Q", "נסו צירופי כניסות, וקבעו איזו נורה היא הנשא (קארי):", "Cout = LEDR ?",
             "@A", "שימו את מספר הנורה בבינארי במתגים:", "SW1 SW0",
             "LEDR0 = 00     LEDR1 = 01     LEDR2 = 10     LEDR3 = 11", "לחצו לבדיקה על הכפתור:", "KEY0",
             "אחרי תשובה נכונה תראו את מספר הנורה ב-", "HEX0",
             "@H", "רמז: שתי הנורות האחרות לא משתנות כשמזיזים רק את המתג הזה:", "Cin = SW7",
             "כשכל המתגים למטה, המחבר רואה בדיוק כניסה אחת שהיא 1."],
            lambda q, p: (p[0].index(1), 0x3)),
           (["@G", "אותו מחבר מלא (פול אדר) עם מהפך (אינוורטר) מוסתר.", "A = SW9     B = SW8     Cin = SW7",
             "מספר נורת הנשא (קארי) מוצג ב-", "HEX0",
             "@Q", "איזו כניסה עוברת דרך המהפך (אינוורטר)?",
             "@A", "שימו את הכניסה במתגים:", "SW3 SW2", "A = 00     B = 01     Cin = 10", "לחצו לבדיקה על הכפתור:",
             "KEY0", "אחרי תשובה נכונה תראו את מספר הכניסה ב-", "HEX1",
             "@H",
             "רמז: הסכום (סאם) והנשא (קארי) כבויים שניהם רק כשהמחבר רואה שלוש כניסות 0. התחילו כשכל המתגים למטה, והרימו כל פעם מתג אחד בלבד."],
            lambda q, p: (p[1] << 2, 0xC))]))

# Q12: a ripple-carry adder with a hidden B, Cin = 0; only the Cout lamp: B = 16 - the smallest A that lights it
QS.append(tq("RIPPLE", "מחבר אדווה עם מספר מוסתר", list(range(1, 16)), inputs=[9, 8, 7, 6], echo={5: [9, 8, 7, 6]},
    nleds=5, leds=lambda b, k, a: [0, 0, 0, 0, int(a + b >= 16)],
    reveal={1: ([0], 0, 4, "hex")}, describe=lambda b: f"B = {b}: Cout from A = {16 - b}",
    B=["switches:   A = SW9..SW6 (HEX5)", "lamps:   Cout = LEDR4     LEDR3..LEDR0 off", "answer:   SW3..SW0 = B",
       "after a right answer:   HEX0 = B"],
    steps=[(["@G", "בלוח מחבר אדווה (ריפל קארי אדר) של 4 ביטים, בלי נשא כניסה (קארי אין). המספר השני מוסתר:",
             "S = A + B     Cin = 0", "את המספר הראשון אתם בוחרים במתגים:", "A = SW9 SW8 SW7 SW6", "HEX5 = A",
             "נורות הסכום (סאם) כבויות. רק נורה אחת עובדת, נורת נשא היציאה (קארי אאוט):", "Cout = LEDR4",
             "הספרות בתצוגה בבסיס 16:", HEXDIG,
             "@Q", "מה המספר המוסתר?", "B = ?",
             "@A", "שימו את המספר בבינארי במתגים:", "SW3 SW2 SW1 SW0 = B3 B2 B1 B0", UPONE, "לחצו לבדיקה על הכפתור:",
             "KEY0", "אחרי תשובה נכונה תראו את המספר המוסתר ב-", "HEX0 = B",
             "@H", "רמז: מצאו את המספר הקטן ביותר במתגים שמדליק את נורת הנשא (קארי). בו הסכום המלא הוא בדיוק 16:",
             "A + B = 16"],
            lambda q, b: (b, 0xF))]))

# Q13: a ripple-carry adder with one broken full adder, B on the display: which full adder, which fault
VBR = [(k, f, b) for k in range(4) for f in range(2) for b in (5, 6, 7, 9, 10, 11, 13, 14)]
def br_sum(p, a):
    k, f, b = p
    c, s = 0, 0
    for i in range(4):
        x, y = (a >> i) & 1, (b >> i) & 1
        si, ci = x ^ y ^ c, int(x + y + c >= 2)
        if i == k:
            if f == 0:
                ci = 0
            else:
                si ^= 1
        s |= si << i
        c = ci
    return s | (c << 4)
# keep only variants the student can identify: the table differs from the correct adder and from every other fault (same B)
_brt = lambda p: tuple(br_sum(p, a) for a in range(16))
VBR = [p for p in VBR if _brt(p) != tuple(a + p[2] for a in range(16))
       and all(_brt(p) != _brt((k, f, p[2])) for k in range(4) for f in range(2) if (k, f) != p[:2])]
# n = 2: HEX5 = A (the input switches, as data: an echo on a data digit would clash with it), HEX4 = B
QS.append(tq("BROKENFA", "מחבר מלא מקולקל", VBR, inputs=[9, 8, 7, 6], n=2,
    data=lambda p, k, a: [a, p[2]], nleds=5, leds=lambda p, k, a: [(br_sum(p, a) >> i) & 1 for i in range(5)],
    reveal={1: ([0], 0, 2, "hex"), 2: ([1], 2, 1, "hex")},
    describe=lambda p: f"B = {p[2]}, FA{p[0]} {'carry stuck at 0' if p[1] == 0 else 'sum inverted'}",
    B=["switches:   A = SW9..SW6 (HEX5)     display:   HEX4 = B", "lamps:   S = LEDR3..LEDR0     Cout = LEDR4 (the broken adder)",
       "answer:   SW1 SW0 = the broken full adder, then SW2 = the fault (0 carry stuck at 0, 1 sum inverted)",
       "after a right answer:   HEX0 = the full adder     HEX1 = the fault"],
    steps=[(["@G", "בלוח מחבר אדווה (ריפל קארי אדר) של 4 מחברים מלאים (פול אדר), ואחד מהם מקולקל.", "S = A + B",
             "בתצוגה המספר השני, 4 ביטים בבסיס 16 (הקסדצימלי):", "HEX4 = B", "הספרות בתצוגה בבסיס 16:", HEXDIG,
             "את המספר הראשון אתם בוחרים במתגים, והנורות מראות מה המעגל המקולקל מוציא:", "A = SW9 SW8 SW7 SW6",
             "HEX5 = A", "S = LEDR3 LEDR2 LEDR1 LEDR0     Cout = LEDR4", "המחברים ממוספרים מימין, והימני הוא 0:",
             "FA3 FA2 FA1 FA0",
             "@Q", "נסו כמה מספרים במתגים, השוו את הנורות לחשבון שלכם, וקבעו איזה מחבר מלא (פול אדר) מקולקל.",
             "@A", "שימו את מספר המחבר בבינארי במתגים:", "SW1 SW0", "FA0 = 00     FA1 = 01     FA2 = 10     FA3 = 11",
             "לחצו לבדיקה על הכפתור:", "KEY0", "אחרי תשובה נכונה תראו את מספר המחבר ב-", "HEX0",
             "@H", "רמז: מחבר שהסכום (סאם) שלו הפוך (אינוורטד) טועה בביט הסכום שלו.",
             "מחבר שהנשא (קארי) שלו תקוע על 0 (סטאק את זירו) טועה רק כשהוא צריך להוציא נשא, והטעות נראית בביט שמשמאלו."],
            lambda q, p: (p[0], 0x3)),
           (["@G", "אותו מחבר אדווה (ריפל קארי אדר), עם אותו מחבר מלא (פול אדר) מקולקל.", "HEX4 = B",
             "הספרות בתצוגה בבסיס 16:", HEXDIG, "A = SW9 SW8 SW7 SW6", "HEX5 = A",
             "S = LEDR3 LEDR2 LEDR1 LEDR0     Cout = LEDR4", "מספר המחבר המקולקל מוצג ב-", "HEX0",
             "@Q", "מה התקלה בו?",
             "@A", "שימו את סוג התקלה במתג.", "הנשא (קארי) שיוצא ממנו תקוע על 0 (סטאק את זירו):", "SW2 = 0",
             "ביט הסכום (סאם) שלו הפוך (אינוורטד):", "SW2 = 1", "לחצו לבדיקה על הכפתור:", "KEY0",
             "אחרי תשובה נכונה תראו את סוג התקלה ב-", "HEX1",
             "@H", "רמז: בחרו מספר במתגים שאיתו לא נוצר אף נשא (קארי) בשרשרת. אז רק סכום (סאם) הפוך יראה טעות."],
            lambda q, p: (p[1] << 2, 0x4))]))

# Q14: the ripple-carry delay N tFA; N (decimal) on HEX5 HEX4, tFA on HEX3; the answer in decimal on HEX2..HEX0
QS.append(tq("RIPPLEDELAY", "השהיה של מחבר אדווה", [(n, t) for n in (4, 8, 16, 32) for t in range(2, 10)], n=3,
    data=lambda p, k, x: [p[0] // 10, p[0] % 10, p[1]],
    reveal={1: ([2, 1, 0], 0, 9, "dec")}, describe=lambda p: f"{p[0]} x {p[1]} = {p[0] * p[1]} ns",
    B=["display:   HEX5 HEX4 = N (decimal)     HEX3 = tFA (ns)", "answer:   SW8..SW0 = t_ripple (binary)",
       "after a right answer:   HEX2 HEX1 HEX0 = t_ripple (decimal)", "no input switches, the LEDs are off"],
    steps=[(["@G", "נתון מחבר אדווה (ריפל קארי אדר): שרשרת של מחברים מלאים (פול אדר).",
             "בתצוגה הנתונים שלו, במספרים עשרוניים:", "HEX5 HEX4 = N (bits)", "HEX3 = tFA (ns)",
             "ההשהיה (דיליי) של מחבר מלא אחד היא:", "tFA",
             "@Q", "חשבו את ההשהיה (דיליי) של כל מחבר האדווה (ריפל קארי אדר), בננו-שניות:", "t_ripple = N tFA",
             "@A", "שימו את התוצאה בבינארי על מתגי התשובה:", "256 = SW8   128 = SW7   64 = SW6   32 = SW5   16 = SW4",
             "8 = SW3   4 = SW2   2 = SW1   1 = SW0", "מתג למעלה = 1.", "דוגמה, עם מספר אחר:",
             "50 = 000110010 = SW5 + SW4 + SW1", "אחרי תשובה נכונה תראו בתצוגה את מה שחישבתם:",
             "HEX2 HEX1 HEX0 = t_ripple",
             "@H", "רמז: הנשא (קארי) עובר דרך כל המחברים המלאים (פול אדר) בשרשרת, אחד אחרי השני."],
            lambda q, p: (p[0] * p[1], 0x1FF))]))

# Q15: signed overflow of a 4-bit adder with a hidden B, only the overflow lamp: the sign of B, then B
def ovf(a, b):
    s = (a + b) & 15
    return int((a & 8) == (b & 8) and (s & 8) != (a & 8))
QS.append(tq("OVERFLOW", "גלישה בחיבור עם סימן", list(range(1, 16)), inputs=[9, 8, 7, 6], echo={5: [9, 8, 7, 6]},
    nleds=1, leds=lambda b, k, a: [ovf(a, b)],
    reveal={1: ([0], 3, 1, "hex"), 2: ([1], 0, 4, "hex")},
    describe=lambda b: f"B = {b:04b} ({b - 16 if b & 8 else b})",
    B=["switches:   A = SW9..SW6 (HEX5)", "lamps:   overflow = LEDR0", "answer:   SW3 = the sign of B, then SW3..SW0 = B",
       "after a right answer:   HEX0 = the sign bit     HEX1 = B"],
    steps=[(["@G", "בלוח מחבר (אדר) של 4 ביטים עם סימן, במשלים ל-2 (טוּז קומפלמנט).",
             "המספר הראשון על מתגי הכניסה, והמספר השני מוסתר:", "S = A + B", "A = SW9 SW8 SW7 SW6", "HEX5 = A",
             "הנורה מראה רק אם יש גלישה (אוברפלו):", "overflow = LEDR0", "הספרות בתצוגה בבסיס 16:", HEXDIG,
             "@Q", "נסו את כל 16 הערכים של המספר הראשון, ורשמו באילו מהם הנורה נדלקת.",
             "האם המספר המוסתר חיובי או שלילי?",
             "@A", "שימו את התשובה על המתג השמאלי של התשובה:", "B > 0   ->   SW3 = 0", "B < 0   ->   SW3 = 1",
             "אחרי תשובה נכונה תראו בתצוגה את הביט שמצאתם:", "HEX0 = sign bit of B",
             "@H", "רמז: גלישה (אוברפלו) קורית רק כששני המספרים באותו סימן.",
             "במשלים ל-2 (טוּז קומפלמנט) מספר שלילי כשהביט השמאלי שלו 1:", "A < 0   if   SW9 = 1"],
            lambda q, b: (b & 8, 0x8)),
           (["@G", "אותו מחבר (אדר) של 4 ביטים במשלים ל-2 (טוּז קומפלמנט), ואותו מספר מוסתר.", "S = A + B",
             "הנורה מראה רק אם יש גלישה (אוברפלו):", "overflow = LEDR0", "הספרות בתצוגה בבסיס 16:", HEXDIG,
             "@Q", "מה המספר המוסתר?",
             "@A", "שימו אותו על מתגי התשובה, 4 ביטים במשלים ל-2:", "SW3 SW2 SW1 SW0 = B", "מתג למעלה = 1.",
             "המתג השמאלי הוא הסימן שמצאתם בשלב הקודם.", "אחרי תשובה נכונה תראו בתצוגה את מה שמצאתם:", "HEX1 = B",
             "@H", "רמז: ספרו בכמה ערכים של המספר הראשון יש גלישה (אוברפלו).",
             "אחר כך חשבו על דף: בכמה ערכים יש גלישה כשמחברים מספר חיובי קטן? מה הקשר בין המספרים?"],
            lambda q, b: (b, 0xF))]))
