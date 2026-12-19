# -*- coding: utf-8 -*-
# Week 10 topic 2 (Q25-Q38) in the lecturer's template (2026-12-19): shifters, multipliers, dividers.
# The slide's rule, a question, a binary answer and a hint on every screen (Itay Meny's principles). Investigate questions
# keep their hidden circuit; no step is copied from a lamp or from the display. Instructor only.
import os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, "C:/DE10/solutions/week9/class_exercise")
from tpl_w9 import tq, balanced, HEXDIG, UPONE
from tpl_w10_a import sv, SIGNED1, SIGNED2
from tpl_w10_c import ans, yesno

QS = []
SHN = ["sll (<<)", "srl (>>)", "sra (>>>)"]
SHC = "0 = <<     1 = >>     2 = >>>"
SHRULE = ["<<   moves left, fills 0 on the right", ">>   moves right, fills 0 on the left", ">>>  moves right, fills the sign bit on the left"]
def shf(t, k, a):
    if t == 0:
        return (a << k) & 15
    if t == 1:
        return a >> k
    return (sv(a) >> k) & 15

# Q25, slides 19-20: a shifter of unknown kind and amount; A on the switches, Y on the lamps
VSH = [(t, k) for t in range(3) for k in (1, 2, 3)]
QS.append(tq("SHIFTKIND", "איזו הזזה?", VSH, inputs=[9, 8, 7, 6], echo={5: [9, 8, 7, 6]},
    nleds=4, leds=lambda p, k, a: [(shf(p[0], p[1], a) >> i) & 1 for i in range(4)],
    reveal={1: ([0], 0, 2, "hex"), 2: ([1], 0, 2, "hex")}, describe=lambda p: f"{SHN[p[0]]} {p[1]}",
    B=["switches:   A = SW9..SW6 (HEX5)", "lamps:   Y = LEDR3..LEDR0", "answer:   SW1 SW0 = the kind (0 <<, 1 >>, 2 >>>), then the amount",
       "after a right answer:   HEX0 = the kind     HEX1 = the amount"],
    steps=[(["@G", "שקפים 19-20: שלושה סוגי הזזה (שיפט):"] + SHRULE +
            ["בלוח מזיז (שיפטר) של 4 ביטים. הסוג וכמה מקומות הוא מזיז מוסתרים.", "A = SW9..SW6 (HEX5)     Y = LEDR3..LEDR0",
             "@Q", "נסו מספרים. איזה סוג הזזה?", SHC] +
            ans("SW1 SW0 = 0, 1 or 2", "HEX0") +
            ["@H", "רמז: נסו מספר שהביט השמאלי שלו 1, למשל:", "1000", "רק בהזזה האריתמטית ימינה (>>>) נכנסים אחדים משמאל."],
            lambda q, p: (p[0], 0x3)),
           (["@G", "אותו לוח. סוג ההזזה מוצג ב-", "HEX0", "@Q", "בכמה מקומות הוא מזיז?", "shamt = ?"] +
            ans("SW1 SW0 = shamt", "HEX1", False) +
            ["@H", "רמז: שימו מספר עם 1 אחד בלבד, ובדקו כמה מקומות הוא זז:", "0001     1000"],
            lambda q, p: (p[1], 0x3))]))

# Q26, slide 19: a register that shifts itself one place per clock edge. Step 1: the kind (q now on the switches, the next
# q on the lamps); steps 2-3: computed, the lamps off (no copying twice)
VSS = [(0, r) for r in range(1, 16)] + [(1, r) for r in range(8, 16)] + [(2, r) for r in range(8, 15)]
def ss_stop(p):
    q_, k = p[1], 0
    while shf(p[0], 1, q_) != q_:
        q_, k = shf(p[0], 1, q_), k + 1
    return k
QS.append(tq("SHIFTSEQ", "הזזה בכל עליית שעון", VSS, n=1, data=lambda p, k, x: [p[1]], inputs=[9, 8, 7, 6], echo={4: [9, 8, 7, 6]},
    bystep=True, nleds=4, leds=lambda p, k, s: [(shf(p[0], 1, s) >> i) & 1 if k == 1 else 0 for i in range(4)],
    reveal={1: ([0], 0, 2, "hex"), 2: ([1], 0, 4, "hex"), 3: ([2], 0, 3, "hex")},
    describe=lambda p: f"start {p[1]:04b}, {SHN[p[0]]} 1 per clock edge: 2 edges {shf(p[0], 2, p[1]):04b}, stops after {ss_stop(p)}",
    B=["display:   HEX5 = the start value     switches:   q = SW9..SW6 (HEX4)", "lamps (step 1 only):   q after the next clock edge = LEDR3..LEDR0",
       "answer:   SW1 SW0 = the kind, then SW3..SW0 = q after 2 edges, then SW2..SW0 = edges until it stops",
       "after a right answer:   HEX0 = the kind     HEX1 = q after 2 edges     HEX2 = edges"],
    steps=[(["@G", "בלוח אוגר (רג'יסטר) שמזיז את עצמו במקום אחד בכל עליית שעון (קלוק).", "שקף 19:"] + SHRULE +
            ["על המתגים ערך האוגר עכשיו, ובנורות הערך שלו אחרי עליית השעון הבאה:", "q = SW9..SW6 (HEX4)     next q = LEDR3..LEDR0",
             "@Q", "נסו ערכים. איזו הזזה?", SHC] +
            ans("SW1 SW0 = 0, 1 or 2", "HEX0") +
            ["@H", "רמז: נסו ערך שהביט השמאלי שלו 1. מה נכנס משמאל?"],
            lambda q, p: (p[0], 0x3)),
           (["@G", "אותו אוגר. סוג ההזזה מוצג ב-", "HEX0", "הנורות כבויות עכשיו.", "האוגר מתחיל בערך שבתצוגה:", "HEX5 = start",
             "@Q", "חשבו: מה ערך האוגר אחרי שתי עליות שעון?", "q after 2 clock edges = ?"] +
            ans("SW3 SW2 SW1 SW0 = q", "HEX1", False) +
            ["@H", "רמז: שתי הזזות של מקום אחד הן הזזה אחת של שני מקומות."],
            lambda q, p: (shf(p[0], 2, p[1]), 0xF)),
           (["@G", "אותו אוגר, מאותו ערך התחלה.", "@Q", "אחרי כמה עליות שעון הערך מפסיק להשתנות?"] +
            ans("SW2 SW1 SW0 = edges", "HEX2", False) +
            ["@H", "רמז: בהזזה לוגית הוא נעצר כשכולו 0000. בהזזה אריתמטית של מספר שלילי הוא נעצר ב-1111."],
            lambda q, p: (ss_stop(p), 0x7))]))

# Q27, slide 21: a left shift multiplies by a power of 2; which shift for x M, then A x M
VSM = balanced([(a, m) for a in range(1, 16) for m in (2, 4, 8)], lambda p: p[1], 120, 2701)
QS.append(tq("SHIFTMUL", "הזזה שמאלה = כפל", VSM, n=2, data=lambda p, k, x: list(p),
    reveal={1: ([0], 0, 2, "hex"), 2: ([2, 1, 0], 0, 7, "dec")},
    describe=lambda p: f"{p[0]} x {p[1]} = {p[0]} << {p[1].bit_length() - 1} = {p[0] * p[1]}",
    B=["display:   HEX5 = A     HEX4 = M (2, 4 or 8)", "answer:   SW1 SW0 = N with A x M = A << N, then SW6..SW0 = A x M",
       "after a right answer:   HEX0 = N, then HEX2..HEX0 = A x M (decimal)", "no input switches, the LEDs are off"],
    steps=[(["@G", "שקף 21: הזזה (שיפט) שמאלה במקום אחד מכפילה ב-2:", "A << N = A x 2^N",
             "בתצוגה מספר, וכופל:", "HEX5 = A     HEX4 = M", "הספרות בתצוגה בבסיס 16:", HEXDIG,
             "@Q", "בכמה מקומות צריך להזיז שמאלה כדי לכפול בכופל שבתצוגה?", "A x M = A << N", "N = ?"] +
            ans("SW1 SW0 = N", "HEX0") +
            ["@H", "רמז: כמה פעמים צריך לכפול ב-2 כדי להגיע לכופל?", "2 = 2^1     4 = 2^2     8 = 2^3"],
            lambda q, p: (p[1].bit_length() - 1, 0x3)),
           (["@G", "אותם מספרים.", "@Q", "חשבו את המכפלה בעזרת ההזזה, 7 ביטים:", "A << N"] +
            ans("SW6 SW5 SW4 SW3 SW2 SW1 SW0 = A << N", "HEX2 HEX1 HEX0", False, "אותה בעשרוני") +
            ["@H", "רמז: כתבו את המספר בבינארי והוסיפו מימין אפסים, כמספר המקומות."],
            lambda q, p: (p[0] * p[1], 0x7F))]))

# Q28, slide 21: a logical right shift divides by a power of 2 (integer division); A decimal on the display
VSD = [(a, n) for a in range(10, 64) for n in (1, 2, 3)][::2]
QS.append(tq("SHIFTDIV", "הזזה לוגית ימינה = חילוק שלם", VSD, n=3, data=lambda p, k, x: [p[0] // 10, p[0] % 10, p[1]],
    reveal={1: ([1, 0], 0, 6, "dec"), 2: ([2, 1, 0], 0, 6, "dec")},
    describe=lambda p: f"{p[0]} = {p[0]:06b}, >> {p[1]} = {p[0] >> p[1]}",
    B=["display:   HEX5 HEX4 = A (decimal)     HEX3 = N", "answer:   SW5..SW0 = A, then A >> N",
       "after a right answer:   HEX1 HEX0 = A, then HEX2..HEX0 = A >> N (decimal)", "no input switches, the LEDs are off"],
    steps=[(["@G", "שקף 21: הזזה (שיפט) לוגית ימינה במקום אחד מחלקת ב-2, וזורקת את השארית:", "A >> N = A / 2^N",
             "בתצוגה מספר בלי סימן (אנסיינד) בעשרוני, וכמה מקומות להזיז:", "HEX5 HEX4 = A     HEX3 = N",
             "@Q", "כתבו את המספר בבינארי, 6 ביטים.", "A = ?"] +
            ans("SW5 SW4 SW3 SW2 SW1 SW0 = A", "HEX1 HEX0") +
            ["@H", "רמז: פרקו לחזקות של 2:", "32     16     8     4     2     1"],
            lambda q, p: (p[0], 0x3F)),
           (["@G", "אותו מספר.", "@Q", "הזיזו אותו ימינה. מה התוצאה?", "A >> N"] +
            ans("SW5 SW4 SW3 SW2 SW1 SW0 = A >> N", "HEX2 HEX1 HEX0", False, "אותה בעשרוני") +
            ["@H", "רמז: מחקו מימין ביטים כמספר המקומות. זה החילוק השלם, בלי השארית."],
            lambda q, p: (p[0] >> p[1], 0x3F))]))

# Q29, slide 21: an arithmetic right shift of a negative number (rounds down); |A| on the display
VSR = [(a, n) for a in range(1, 9) for n in (1, 2)]
QS.append(tq("SRADIV", "הזזה אריתמטית ימינה = חילוק", VSR, n=2, data=lambda p, k, x: list(p),
    reveal={1: ([0], 0, 4, "hex"), 2: ([1], 0, 4, "hex")},
    describe=lambda p: f"-{p[0]} = {-p[0] & 15:04b}, >>> {p[1]} = {(-p[0] >> p[1]) & 15:04b} ({-p[0] >> p[1]})",
    B=["display:   A = minus HEX5     HEX4 = N", "answer:   SW3..SW0 = A in two's complement, then A >>> N",
       "after a right answer:   HEX0 = A     HEX1 = A >>> N", "no input switches, the LEDs are off"],
    steps=[(["@G", "שקף 21: הזזה (שיפט) אריתמטית ימינה מחלקת ב-2 גם מספר שלילי. משמאל נכנס ביט הסימן:", "A >>> N",
             "בתצוגה מספר שלילי. התצוגה מראה את הגודל שלו, בלי המינוס:", "A = - HEX5     N = HEX4",
             "@Q", "כתבו את המספר השלילי במשלים ל-2 (טו'ז קומפלימנט), 4 ביטים."] +
            ans("SW3 SW2 SW1 SW0 = A", "HEX0") +
            ["@H", "רמז: כתבו את הגודל בבינארי, הפכו כל ביט והוסיפו 1.", SIGNED2],
            lambda q, p: (-p[0] & 15, 0xF)),
           (["@G", "המספר במשלים ל-2 מוצג ב-", "HEX0", "@Q", "הזיזו אותו אריתמטית ימינה. מה התוצאה?", "A >>> N"] +
            ans("SW3 SW2 SW1 SW0 = A >>> N", "HEX1", False) +
            ["@H", "רמז: מחקו מימין ביטים כמספר המקומות, ומלאו משמאל ב-1. בדיקה: התוצאה היא החילוק, מעוגל כלפי מטה."],
            lambda q, p: ((-p[0] >> p[1]) & 15, 0xF))]))

# Q30, slide 21: a left shift of a negative number in 5 bits, and when it stops being a multiplication
VSN = balanced([(a, n) for a in range(1, 10) for n in (1, 2, 3)], lambda p: int(-p[0] << p[1] >= -16), 27, 3001)
QS.append(tq("SLLNEG", "הזזה שמאלה של מספר שלילי", VSN, n=2, data=lambda p, k, x: list(p),
    reveal={1: ([1, 0], 0, 5, "hex"), 2: ([1, 0], 0, 5, "hex"), 3: ([2], 0, 1, "hex")},
    describe=lambda p: f"-{p[0]} = {-p[0] & 31:05b}, << {p[1]} = {(-p[0] << p[1]) & 31:05b}, still x 2^N: {int(-p[0] << p[1] >= -16)}",
    B=["display:   A = minus HEX5     HEX4 = N", "answer:   SW4..SW0 = A (5 bits), then A << N, then SW0 = still a multiplication",
       "after a right answer:   HEX1 HEX0 = A, then A << N (hex)     HEX2 = still a multiplication", "no input switches, the LEDs are off"],
    steps=[(["@G", "שקף 21: הזזה (שיפט) שמאלה מכפילה ב-2 גם מספר שלילי, כל עוד התוצאה נכנסת בביטים:", "A << N = A x 2^N",
             "בתצוגה מספר שלילי. התצוגה מראה את הגודל שלו, בלי המינוס:", "A = - HEX5     N = HEX4",
             "@Q", "כתבו את המספר השלילי במשלים ל-2 (טו'ז קומפלימנט), 5 ביטים."] +
            ans("SW4 SW3 SW2 SW1 SW0 = A", "HEX1 HEX0", what="אותה בבסיס 16") +
            ["@H", "רמז: כתבו את הגודל ב-5 ביטים, הפכו כל ביט והוסיפו 1."],
            lambda q, p: (-p[0] & 31, 0x1F)),
           (["@G", "המספר מוצג ב-", "HEX1 HEX0", "בבסיס 16.", "@Q", "הזיזו אותו שמאלה, 5 ביטים, וממלאים ב-0 מימין:", "A << N"] +
            ans("SW4 SW3 SW2 SW1 SW0 = A << N", "HEX1 HEX0", False, "אותה בבסיס 16") +
            ["@H", "רמז: הוסיפו אפסים מימין, וזרקו את הביטים שיוצאים משמאל. נשארים 5 ביטים."],
            lambda q, p: ((-p[0] << p[1]) & 31, 0x1F)),
           (["@G", "התוצאה מוצגת ב-", "HEX1 HEX0", "במספר עם סימן (סיינד) של 5 ביטים יש מספרים ממינוס 16 עד 15.",
             "@Q", "האם התוצאה עדיין שווה לכפל?", "A << N = A x 2^N ?"] +
            yesno("SW0 = equal", "HEX2") +
            ["@H", "רמז: חשבו את המכפלה בעשרוני. אם היא קטנה ממינוס 16, היא לא נכנסת ב-5 ביטים, ויש גלישה (אוברפלואו)."],
            lambda q, p: (int(-p[0] << p[1] >= -16), 0x1))]))

# Q31, slide 20: a shifter with one stuck output; A and shamt on the switches
VSB = [(t, k, s) for t in range(2) for k in range(4) for s in range(2)]
def sbug(p, r):
    a, sh = r >> 2, r & 3
    y = (a << sh) & 15 if p[0] == 0 else a >> sh
    return (y & ~(1 << p[1])) | (p[2] << p[1])
QS.append(tq("SHIFTBUG", "מזיז עם יציאה תקועה", VSB, inputs=[9, 8, 7, 6, 5, 4], echo={5: [9, 8, 7, 6], 4: [5, 4]},
    nleds=4, leds=lambda p, k, r: [(sbug(p, r) >> i) & 1 for i in range(4)],
    reveal={1: ([0], 0, 1, "hex"), 2: ([1], 0, 2, "hex"), 3: ([2], 0, 1, "hex")},
    describe=lambda p: f"{SHN[p[0]]}, LEDR{p[1]} stuck at {p[2]}",
    B=["switches:   A = SW9..SW6 (HEX5)     shamt = SW5 SW4 (HEX4)", "lamps:   Y = LEDR3..LEDR0 (one output stuck)",
       "answer:   SW0 = the direction, then SW1 SW0 = the stuck lamp, then SW0 = its value",
       "after a right answer:   HEX0 = direction     HEX1 = lamp     HEX2 = value"],
    steps=[(["@G", "שקף 20: מזיז (שיפטר) של 4 ביטים בנוי ממרבבים (מוקסים). אות היציאה שלו נתקע (סטאק) אם חוט אחד שבור:",
             "stuck at 0: always 0     stuck at 1: always 1",
             "בלוח מזיז, ואחת מארבע היציאות שלו תקועה:", "A = SW9..SW6 (HEX5)     shamt = SW5 SW4 (HEX4)     Y = LEDR3..LEDR0",
             "@Q", "נסו מספרים. לאיזה כיוון הוא מזיז?", "0 = << (left)     1 = >> (right)"] +
            yesno("SW0 = 1 if >>", "HEX0") +
            ["@H", "רמז: שימו מספר עם 1 אחד, ושנו את מספר המקומות. לאן הוא זז?"],
            lambda q, p: (p[0], 0x1)),
           (["@G", "אותו לוח. הכיוון מוצג ב-", "HEX0", "@Q", "איזו יציאה תקועה?", "LEDR ?"] +
            ans("SW1 SW0 = the lamp number", "HEX1", False) +
            ["@H", "רמז: שימו 0000 ואחר כך 1111, בלי הזזה:", "shamt = 00", "איזו נורה לא משתנה?"],
            lambda q, p: (p[1], 0x3)),
           (["@G", "אותו לוח. היציאה התקועה מוצגת ב-", "HEX1", "@Q", "על איזה ערך היא תקועה?"] +
            yesno("SW0 = 1 if stuck at 1", "HEX2") +
            ["@H", "רמז: הנורה התקועה תמיד דולקת, או תמיד כבויה?"],
            lambda q, p: (p[2], 0x1))]))

# Q32, slides 22-23: a partial product, then the whole product
VMU = random.Random(103).sample([(a, b) for a in range(1, 16) for b in range(1, 16)], 200)
QS.append(tq("PARTIAL", "מכפלות חלקיות", VMU, n=2, data=lambda p, k, x: list(p),
    reveal={1: ([1, 0], 0, 6, "hex"), 2: ([2, 1, 0], 0, 8, "dec")},
    describe=lambda p: f"{p[0]} x {p[1]}: PP2 {(p[0] if p[1] >> 2 & 1 else 0) << 2}, P {p[0] * p[1]}",
    B=["display:   HEX5 = A     HEX4 = B", "answer:   SW5..SW0 = PP2, then SW7..SW0 = A x B",
       "after a right answer:   HEX1 HEX0 = PP2 (hex), then HEX2..HEX0 = A x B (decimal)", "no input switches, the LEDs are off"],
    steps=[(["@G", "שקפים 22-23: המכפל (מולטיפלייר) מחבר מכפלות חלקיות (פרשל פרודקטס). כל ביט של המספר השני נותן אחת:",
             "PPk = (Bk ? A : 0) << k", "P = PP0 + PP1 + PP2 + PP3",
             "בתצוגה שני מספרים של 4 ביטים:", "HEX5 = A     HEX4 = B", "הספרות בתצוגה בבסיס 16:", HEXDIG,
             "@Q", "חשבו את המכפלה החלקית של ביט 2 של המספר השני, 6 ביטים:", "PP2 = (B2 ? A : 0) << 2"] +
            ans("SW5 SW4 SW3 SW2 SW1 SW0 = PP2", "HEX1 HEX0", what="אותה בבסיס 16") +
            ["@H", "רמז: אם ביט 2 של המספר השני הוא 0, התשובה 0. אם הוא 1, זה המספר הראשון עם שני אפסים מימין."],
            lambda q, p: ((p[0] if (p[1] >> 2) & 1 else 0) << 2, 0x3F)),
           (["@G", "אותם מספרים.", "@Q", "חשבו את המכפלה כולה, 8 ביטים:", "P = A x B"] +
            ans("SW7 SW6 SW5 SW4 SW3 SW2 SW1 SW0 = P", "HEX2 HEX1 HEX0", False, "אותה בעשרוני") +
            ["@H", "רמז: כתבו את ארבע המכפלות החלקיות אחת מתחת לשנייה וחברו. בדיקה: הכפילו בעשרוני."],
            lambda q, p: (p[0] * p[1], 0xFF))]))

# Q33, slide 23: a multiplier with a hidden B; find B, then compute 15 x B
QS.append(tq("MULTHIDDEN", "מכפל עם מספר מוסתר", list(range(2, 16)), inputs=[9, 8, 7, 6], echo={5: [9, 8, 7, 6]},
    nleds=8, leds=lambda b, k, a: [((a * b) >> i) & 1 for i in range(8)],
    reveal={1: ([0], 0, 4, "hex"), 2: ([2, 1], 0, 8, "hex")}, describe=lambda b: f"A x {b}: 16 x B = {16 * b}",
    B=["switches:   A = SW9..SW6 (HEX5)", "lamps:   P = A x B = LEDR7..LEDR0 (B hidden)", "answer:   SW3..SW0 = B, then SW7..SW0 = 16 x B",
       "after a right answer:   HEX0 = B     HEX2 HEX1 = 16 x B (hex)"],
    steps=[(["@G", "שקף 23: מכפל (מולטיפלייר) של 4 על 4 ביטים נותן מכפלה של 8 ביטים:", "P = A x B",
             "בלוח מכפל, והמספר השני מוסתר:", "A = SW9..SW6 (HEX5)     P = LEDR7..LEDR0",
             "@Q", "מצאו את המספר המוסתר.", "B = ?"] +
            ans("SW3 SW2 SW1 SW0 = B", "HEX0") +
            ["@H", "רמז: איזה מספר ראשון נותן מכפלה ששווה בדיוק למספר השני?", "0001 x B = B"],
            lambda q, b: (b, 0xF)),
           (["@G", "המספר המוסתר מוצג ב-", "HEX0", "@Q", "חשבו את המכפלה ב-16, 8 ביטים:", "16 x B = ?"] +
            ans("SW7 SW6 SW5 SW4 SW3 SW2 SW1 SW0 = P", "HEX2 HEX1", False, "אותה בבסיס 16") +
            ["@H", "רמז: כפל ב-16 הוא הזזה (שיפט) שמאלה בכמה מקומות?", "16 = 2^4"],
            lambda q, b: (16 * b, 0xFF))]))

# Q34, slide 23: an array multiplier with one broken partial-product row; A on the display, B on the switches
VAB = [(k, m, a) for k in range(4) for m in range(2) for a in (5, 7, 11, 13)]
def abug(p, b):
    return p[2] * ((b & ~(1 << p[0])) | (p[1] << p[0]))
QS.append(tq("ARRAYBUG", "מכפל מערך עם שורה שבורה", VAB, n=1, data=lambda p, k, x: [p[2]], inputs=[9, 8, 7, 6], echo={4: [9, 8, 7, 6]},
    nleds=8, leds=lambda p, k, b: [(abug(p, b) >> i) & 1 for i in range(8)],
    reveal={1: ([0], 0, 2, "hex"), 2: ([1], 0, 1, "hex")}, describe=lambda p: f"A = {p[2]}, row PP{p[0]} is always {'A << k' if p[1] else '0'}",
    B=["display:   HEX5 = A     switches:   B = SW9..SW6 (HEX4)", "lamps:   P = LEDR7..LEDR0 (one partial-product row broken)",
       "answer:   SW1 SW0 = the broken row, then SW0 = 1 if it always adds A", "after a right answer:   HEX0 = row     HEX1 = how"],
    steps=[(["@G", "שקף 23: במכפל מערך (אריי מולטיפלייר) כל שורה מוסיפה מכפלה חלקית (פרשל פרודקט):",
             "PPk = (Bk ? A : 0) << k", "P = PP0 + PP1 + PP2 + PP3",
             "בלוח מכפל של 4 על 4, ואחת מארבע השורות שבורה. המספר הראשון בתצוגה, והשני על המתגים:",
             "HEX5 = A     B = SW9..SW6 (HEX4)     P = LEDR7..LEDR0", "הספרות בתצוגה בבסיס 16:", HEXDIG,
             "@Q", "נסו מספרים. איזו שורה שבורה?", "PP0, PP1, PP2 or PP3"] +
            ans("SW1 SW0 = k", "HEX0") +
            ["@H", "רמז: שימו במספר השני ביט 1 אחד בכל פעם. המכפלה צריכה להיות המספר הראשון מוזז. איפה היא שגויה?", "0001     0010     0100     1000"],
            lambda q, p: (p[0], 0x3)),
           (["@G", "אותו לוח. השורה השבורה מוצגת ב-", "HEX0", "@Q", "השורה השבורה תמיד אפס, או תמיד מוסיפה את המספר הראשון?",
             "0 = always 0     1 = always A << k"] +
            yesno("SW0 = 1 if always A << k", "HEX1") +
            ["@H", "רמז: שימו 0000 במספר השני. אם המכפלה לא אפס, השורה תמיד מוסיפה."],
            lambda q, p: (p[1], 0x1))]))

# Q35, slides 24-25: the division identity backwards: A from Q, R and B; then the largest possible R
VDV = random.Random(104).sample([(b, q, r) for b in range(2, 16) for q in range(1, 8) for r in range(b) if q * b + r < 16], 60)
QS.append(tq("DIVIDE", "חילוק: מנה ושארית", VDV, n=3, data=lambda p, k, x: list(p),
    reveal={1: ([0], 0, 4, "hex"), 2: ([1], 0, 4, "hex")},
    describe=lambda p: f"B {p[0]} Q {p[1]} R {p[2]}: A = {p[0] * p[1] + p[2]}",
    B=["display:   HEX5 = B     HEX4 = Q     HEX3 = R", "answer:   SW3..SW0 = A, then the largest R for this B",
       "after a right answer:   HEX0 = A     HEX1 = the largest R", "no input switches, the LEDs are off"],
    steps=[(["@G", "שקפים 24-25: חילוק (דיוויז'ן) נותן מנה (קוושנט) ושארית (רמיינדר):", "A / B = Q + R / B",
             "כלומר:", "A = Q x B + R     0 <= R < B",
             "בתצוגה המחלק, המנה והשארית:", "HEX5 = B     HEX4 = Q     HEX3 = R",
             "@Q", "מה המספר שחילקו?", "A = ?"] +
            ans("SW3 SW2 SW1 SW0 = A", "HEX0") +
            ["@H", "רמז: הכפילו את המנה במחלק, והוסיפו את השארית."],
            lambda q, p: (p[0] * p[1] + p[2], 0xF)),
           (["@G", "אותו מחלק.", "@Q", "מה השארית הגדולה ביותר שאפשר לקבל כשמחלקים בו?"] +
            ans("SW3 SW2 SW1 SW0 = R", "HEX1", False) +
            ["@H", "רמז: השארית תמיד קטנה מהמחלק:", "R < B"],
            lambda q, p: (p[0] - 1, 0xF))]))

# Q36, slide 26: a divider that shows only the remainder, the divisor hidden; find B, then 15 / B
QS.append(tq("REMHIDDEN", "מחלק שמראה רק שארית", list(range(2, 16)), inputs=[9, 8, 7, 6], echo={5: [9, 8, 7, 6]},
    nleds=4, leds=lambda b, k, a: [((a % b) >> i) & 1 for i in range(4)],
    reveal={1: ([0], 0, 4, "hex"), 2: ([1], 0, 4, "hex")}, describe=lambda b: f"A mod {b}: 15 / B = {15 // b}",
    B=["switches:   A = SW9..SW6 (HEX5)", "lamps:   R = A mod B = LEDR3..LEDR0 (B hidden)", "answer:   SW3..SW0 = B, then 1111 / B",
       "after a right answer:   HEX0 = B     HEX1 = 1111 / B"],
    steps=[(["@G", "שקף 26: חילוק (דיוויז'ן) נותן מנה (קוושנט) ושארית (רמיינדר):", "A / B = Q + R / B     0 <= R < B",
             "בלוח מחלק, המחלק מוסתר, והנורות מראות רק את השארית:", "A = SW9..SW6 (HEX5)     R = LEDR3..LEDR0",
             "@Q", "מצאו את המחלק המוסתר.", "B = ?"] +
            ans("SW3 SW2 SW1 SW0 = B", "HEX0") +
            ["@H", "רמז: עלו עם המספר הראשון מ-0000. באיזה מספר השארית חוזרת לראשונה ל-0?"],
            lambda q, b: (b, 0xF)),
           (["@G", "המחלק המוסתר מוצג ב-", "HEX0", "@Q", "בלי לנסות: מה המנה כשמחלקים את 15?", "1111 / B = Q"] +
            ans("SW3 SW2 SW1 SW0 = Q", "HEX1", False) +
            ["@H", "רמז: כמה פעמים המחלק נכנס ב-15? את השארית זורקים."],
            lambda q, b: (15 // b, 0xF))]))

# Q37, slide 26: the divider's algorithm, round by round
def div_iter(a, b, steps):			# the slide's algorithm, the first `steps` iterations: (Q bits so far, R')
    r_, qb = 0, []
    for i in range(3, 3 - steps, -1):
        r = (r_ << 1) | ((a >> i) & 1)
        d = r - b
        if d < 0:
            qb.append(0)
        else:
            qb.append(1); r = d
        r_ = r
    return qb, r_
VDS = [(a, b) for a in range(8, 16) for b in range(1, 4)]
ALG = ["R' = 0", "for i = 3 to 0:", "    R = {R' << 1, A[i]}", "    D = R - B", "    if D < 0:  Q[i] = 0,  R' = R", "    else:      Q[i] = 1,  R' = D"]
QS.append(tq("DIVSTEP", "האלגוריתם של המחלק", VDS, n=2, data=lambda p, k, x: list(p),
    reveal={1: ([0], 0, 1, "hex"), 2: ([1], 0, 4, "hex"), 3: ([2], 0, 4, "hex")},
    describe=lambda p: f"{p[0]} / {p[1]}: Q3 {div_iter(*p, 1)[0][0]}, R' after 2 {div_iter(*p, 2)[1]}, Q {p[0] // p[1]}",
    B=["display:   HEX5 = A     HEX4 = B", "answer:   SW0 = Q[3], then SW3..SW0 = R' after two rounds, then Q",
       "after a right answer:   HEX0 = Q[3]     HEX1 = R'     HEX2 = Q", "no input switches, the LEDs are off"],
    steps=[(["@G", "שקף 26: האלגוריתם של המחלק (דיוויידר). בכל סיבוב מורידים ביט אחד של המחולק, ומנסים לחסר את המחלק:"] + ALG +
            ["בתצוגה מחולק ומחלק:", "HEX5 = A     HEX4 = B", "הספרות בתצוגה בבסיס 16:", HEXDIG,
             "@Q", "הריצו את הסיבוב הראשון. מה ביט המנה?", "i = 3:   Q[3] = ?"] +
            ans("SW0 = Q[3]", "HEX0") +
            ["@H", "רמז: בסיבוב הראשון השארית החלקית היא רק הביט השמאלי של המחולק:", "R = A[3]", "האם המחלק נכנס בה?"],
            lambda q, p: (div_iter(p[0], p[1], 1)[0][0], 0x1)),
           (["@G", "אותם מספרים.", "@Q", "הריצו גם את הסיבוב השני. מה השארית החלקית אחריו?", "i = 3, 2:   R' = ?"] +
            ans("SW3 SW2 SW1 SW0 = R'", "HEX1", False) +
            ["@H", "רמז: הזיזו את השארית החלקית שמאלה, והכניסו מימין את הביט הבא של המחולק:", "R = {R' << 1, A[2]}"],
            lambda q, p: (div_iter(p[0], p[1], 2)[1], 0xF)),
           (["@G", "אותם מספרים.", "@Q", "הריצו את כל ארבעת הסיבובים. מה המנה?", "Q = Q[3] Q[2] Q[1] Q[0]"] +
            ans("SW3 SW2 SW1 SW0 = Q", "HEX2", False) +
            ["@H", "רמז: בדיקה: זה החילוק השלם בעשרוני."],
            lambda q, p: (p[0] // p[1], 0xF))]))

# Q38, slide 27: the size of an N x N array divider
QS.append(tq("DIVARRAY", "מערך המחלק", [2, 3, 4, 5, 6, 7, 8], n=1, data=lambda n, k, x: [n],
    reveal={1: ([1, 0], 0, 7, "dec"), 2: ([1, 0], 0, 5, "dec")}, describe=lambda n: f"N = {n}: {n * n} cells, product {2 * n} bits",
    B=["display:   HEX5 = N (bits)", "answer:   SW6..SW0 = the cells, then SW4..SW0 = the product bits",
       "after a right answer:   HEX1 HEX0 (decimal)", "no input switches, the LEDs are off"],
    steps=[(["@G", "שקף 27: מחלק מערך (אריי דיוויידר) של 4 על 4: ארבע שורות, אחת לכל סיבוב של האלגוריתם, ובכל שורה ארבעה תאים.",
             "כל תא מחסר ביט אחד ובוחר עם מרבב (מוקס).", "בתצוגה רוחב המספרים של מחלק אחר:", "HEX5 = N",
             "@Q", "כמה תאים יש במחלק מערך של רוחב כזה?"] +
            ans("SW6 SW5 SW4 SW3 SW2 SW1 SW0 = cells", "HEX1 HEX0", what="אותה בעשרוני") +
            ["@H", "רמז: שורה לכל ביט של המנה, ובכל שורה תא לכל ביט של המחלק."],
            lambda q, n: (n * n, 0x7F)),
           (["@G", "אותו רוחב. גם המכפל (מולטיפלייר) בשקף 23 בנוי כמערך.", "@Q", "כמה ביטים במכפלה של שני מספרים ברוחב הזה?"] +
            ans("SW4 SW3 SW2 SW1 SW0 = bits", "HEX1 HEX0", False, "אותה בעשרוני") +
            ["@H", "רמז: במכפל של 4 על 4 ביטים יש 8 ביטים במכפלה."],
            lambda q, n: (2 * n, 0x1F))]))
