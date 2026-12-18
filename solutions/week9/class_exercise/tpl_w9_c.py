# -*- coding: utf-8 -*-
# Week 9, part c (2026-12-15): Q33-Q35, Q38-Q48 and the new N1 (CARRYOVF) in the lecturer's template. Instructor only.
# The screen texts are the approved ones (screens_w9_src.json); gen_w9.py swaps these in by name.
import itertools, math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tpl_w9 import tq, balanced, HEXDIG, UPONE

# ================================================================ the screens (one list per step)
# ADDERRACE
S_ADDERRACE_1 = [
    '@G', 'מרוץ: שלושה מחברים (אדרים) של אותו מספר ביטים.', 'ההשהיות (דיליי) של החלקים בננו-שניות, בשלושה דפים. מתגי הדף בוחרים דף:',
     'page 1 (SW9, SW8 down):   HEX5 HEX4 = N     HEX3 = tFA', 'page 2 (SW9 up):   HEX5 = tpg     HEX4 = tpg_block     HEX3 = tAND_OR',
     'page 3 (SW8 up):   HEX5 = tpg_prefix     HEX4 = tXOR', 'N = bits of the adders (decimal)', 'כל הספרות בתצוגה בעשרוני.', '@Q',
     'חשבו את ההשהיה (דיליי) של מחבר אדווה (ריפל קארי אדר):', 't_ripple = N tFA', '@A', 'שימו את התוצאה בבינארי על מתגי התשובה:',
     'SW7..SW0 = t_ripple', '128 = SW7   64 = SW6   32 = SW5   16 = SW4   8 = SW3   4 = SW2   2 = SW1   1 = SW0',
     'אחרי תשובה נכונה תופיע ההשהיה בעשרוני:', 'HEX2 HEX1 HEX0 = t_ripple (ns)', 'רשמו אותה: תצטרכו אותה בשלב 4.', '@H',
     'רמז: הנשא (קארי) עובר בשרשרת דרך כל המחברים המלאים (פול אדר), אחד לכל ביט.']
S_ADDERRACE_2 = [
    '@G', 'אותם נתונים, באותם שלושה דפים.', '@Q', 'חשבו את ההשהיה (דיליי) של מחבר תחיליות (פריפיקס אדר):',
     'tPA = tpg + log2(N) tpg_prefix + tXOR', '@A', 'שימו את התוצאה בבינארי על מתגי התשובה:', 'SW7..SW0 = tPA',
     '128 = SW7   64 = SW6   32 = SW5   16 = SW4   8 = SW3   4 = SW2   2 = SW1   1 = SW0',
     'אחרי תשובה נכונה תופיע ההשהיה בעשרוני, במקום הקודמת:', 'HEX2 HEX1 HEX0 = tPA (ns)', 'רשמו גם אותה.', '@H',
     'רמז: מספר הרמות (לבלס) בעץ התחיליות הוא:', 'log2(N)', 'N = 128   ->   log2(N) = 7']
S_ADDERRACE_3 = [
    '@G', 'אותם נתונים. מחבר הצצה קדימה (קארי לוקאהד אדר) בנוי מבלוקים של 4 ביטים.', '@Q', 'חשבו את ההשהיה (דיליי) שלו:',
     'tCLA = tpg + tpg_block + (N/4 - 1) tAND_OR + 4 tFA', '@A', 'שימו את התוצאה בבינארי על מתגי התשובה:', 'SW7..SW0 = tCLA',
     '128 = SW7   64 = SW6   32 = SW5   16 = SW4   8 = SW3   4 = SW2   2 = SW1   1 = SW0',
     'אחרי תשובה נכונה תופיע ההשהיה בעשרוני, במקום הקודמת:', 'HEX2 HEX1 HEX0 = tCLA (ns)', 'רשמו גם אותה.', '@H',
     'רמז: הנשא (קארי) קופץ על כל הבלוקים חוץ מהאחרון, ובבלוק האחרון עובר דרך 4 מחברים מלאים (פול אדר).']
S_ADDERRACE_4 = [
    '@G', 'שלוש ההשהיות (דיליי) שרשמתם.', '@Q', 'איזה מחבר (אדר) הכי מהיר?', '@A', 'שימו את המחבר על מתגי התשובה:', 'SW1 SW0',
     'ripple = 00     CLA = 01     prefix = 10', 'אחרי תשובה נכונה יופיע הקוד של המנצח:', 'HEX0 = code', '@H',
     'רמז: הכי מהיר = ההשהיה (דיליי) הקטנה ביותר.']
S_ADDERRACE_5 = [
    '@G', 'המחבר (אדר) המנצח שמצאתם בשלב 4.', 'מחבר אדווה (ריפל קארי אדר) הוא רק שרשרת של מחברים מלאים (פול אדר), אחד לכל ביט.', '@Q',
     'האם המנצח צריך יותר חומרה (הארדוור) ממחבר האדווה: יותר שערים, יותר שטח (אריאה) ויותר הספק (פאוור)?', '@A', 'כן - הרימו:', 'SW0',
     'לא - השאירו למטה.', 'אחרי תשובה נכונה יופיע:', 'HEX0 = 1 (more hardware)     HEX0 = 0 (not more)     HEX2 HEX1 = blank', '@H',
     'רמז: הצצה קדימה (קארי לוקאהד) ותחיליות (פריפיקס) מוסיפים שערים שמחשבים את הנשא (קארי) מראש. ראו שקופית 6.']
# SUBNOTB
S_SUBNOTB_1 = [
    '@G', 'הספרות בתצוגה בבסיס 16:', HEXDIG,
     'נתון המחסר (סאבטרקטור) של השקף: מהפכים (אינוורטרים) על המספר השני, ואחריהם מחבר (אדר) עם נשא כניסה (קארי אין) 1:',
     'Y = A - B = A + ~B + 1', 'בתצוגה שני המספרים, 4 ביטים כל אחד:', 'HEX5 = A     HEX4 = B', '@Q', 'חשבו מה יוצא מהמהפכים (אינוורטרים).',
     '@A', 'שימו את התוצאה על מתגי התשובה:', 'SW3..SW0 = ~B', 'ספרה 1 = מתג למעלה.', 'אחרי תשובה נכונה יופיע:', 'HEX0 = ~B', '@H',
     'רמז: מהפך (אינוורטר) הופך כל ביט:', '0 -> 1     1 -> 0']
S_SUBNOTB_2 = [
    '@G', 'אותם מספרים, והיציאה של המהפכים (אינוורטרים) שמצאתם:', 'HEX5 = A     HEX0 = ~B',
     'מחסר (סאבטרקטור) שבו שכחו את ה-1: נשא הכניסה (קארי אין) הוא 0.', '@Q', 'חשבו מה המחסר הזה מוציא, 4 ביטים בלי נשא היציאה (קארי אאוט):',
     'A + ~B', '@A', 'שימו את התוצאה על מתגי התשובה:', 'SW3..SW0 = A + ~B', 'אחרי תשובה נכונה יופיע:', 'HEX1 = A + ~B', '@H',
     'רמז: חברו בבינארי את המספר הראשון ואת היציאה של המהפכים. נשא (קארי) שיוצא מהעמודה השמאלית נזרק.']
S_SUBNOTB_3 = [
    '@G', 'עכשיו המחסר (סאבטרקטור) הנכון, עם נשא כניסה (קארי אין) 1:', 'Y = A + ~B + 1', 'HEX5 = A     HEX4 = B     HEX1 = A + ~B', '@Q',
     'חשבו את התוצאה של המחסר.', '@A', 'שימו את התוצאה על מתגי התשובה:', 'SW3..SW0 = Y', 'אחרי תשובה נכונה יופיע ההפרש:', 'HEX2 = Y = A - B',
     '@H', 'רמז: בדקו את עצמכם: התוצאה ועוד המספר השני צריכים לתת את המספר הראשון (בלי נשא היציאה).']
# EQXNOR
S_EQXNOR_1 = [
    '@G', 'הספרות בתצוגה בבסיס 16:', HEXDIG, 'בלוח משווה השוויון (אקווליטי קומפרטור) של השקף: שער אקס-נור לכל ביט.', 'Xi = Ai XNOR Bi',
     'המספר השני מוסתר. את המספר הראשון אתם בוחרים במתגי הכניסה:', 'A = SW9..SW6 = HEX5', 'הנורות (לדים) מראות את שערי הביטים:',
     'X3 X2 X1 X0 = LEDR3 LEDR2 LEDR1 LEDR0', '@Q', 'בחרו מספר ראשון, הסתכלו על הנורות, ומצאו את המספר המוסתר.', '@A',
     'שימו את המספר המוסתר על מתגי התשובה:', 'SW3..SW0 = B', 'ספרה 1 = מתג למעלה.', 'אחרי תשובה נכונה יופיע המספר המוסתר:', 'HEX0 = B', '@H',
     'רמז: שער אקס-נור נותן 1 כששני הביטים שלו שווים. נסו קודם כניסה פשוטה, למשל:', 'A = 0000']
S_EQXNOR_2 = [
    '@G', 'אותו משווה (קומפרטור). המספר המוסתר כבר בתצוגה:', 'HEX0 = B', '@Q',
     'בלי לנסות במתגים: איזה מספר ראשון ידליק רק את הנורה (לד) הימנית, וישאיר את שלוש האחרות כבויות?', 'X0 = 1     X3 = X2 = X1 = 0', '@A',
     'שימו אותו על מתגי התשובה:', 'SW3..SW0 = A', 'אחרי תשובה נכונה יופיע:', 'HEX1 = A', '@H',
     'רמז: נורה דלוקה = הביטים שווים, נורה כבויה = הביטים שונים. קבעו כל ביט של המספר הראשון לפי הביט של המספר המוסתר.']
# EQCOUNT
S_EQCOUNT_1 = [
    '@G', 'הספרות בתצוגה בבסיס 16:', HEXDIG, 'נתון משווה השוויון (אקווליטי קומפרטור) של השקף: שער אקס-נור לכל ביט, ואחריהם שער וגם (אנד).',
     'Xi = Ai XNOR Bi     Equal = X3 X2 X1 X0', 'בתצוגה שני המספרים, 4 ביטים כל אחד:', 'HEX5 = A     HEX4 = B', '@Q',
     'חשבו את היציאות של ארבעת שערי הביטים.', '@A', 'שימו אותן על מתגי התשובה:', 'SW3 SW2 SW1 SW0 = X3 X2 X1 X0', 'ספרה 1 = מתג למעלה.',
     'אחרי תשובה נכונה יופיעו, כספרה בבסיס 16:', 'HEX0 = X3 X2 X1 X0', '@H',
     'רמז: כתבו את שני המספרים בבינארי זה מעל זה. שער אקס-נור נותן 1 כששני הביטים שלו שווים.']
S_EQCOUNT_2 = [
    '@G', 'אותם מספרים, ויציאות השערים שמצאתם:', 'HEX5 = A     HEX4 = B     HEX0 = X3 X2 X1 X0', '@Q', 'בכמה ביטים שני המספרים שווים?', '@A',
     'שימו את המספר בבינארי על מתגי התשובה:', 'SW2 SW1 SW0 = count', '4 = SW2     2 = SW1     1 = SW0', 'אחרי תשובה נכונה יופיע:',
     'HEX1 = count', '@H', 'רמז: כל 1 ביציאות השערים הוא ביט שבו המספרים שווים.']
# SLTSIGN
S_SLTSIGN_1 = [
    '@G', 'הספרות בתצוגה בבסיס 16:', HEXDIG, 'נתון משווה (קומפרטור) קטן-מ עם סימן של שקף 38.',
     'הוא בנוי ממחסר (סאבטרקטור), והיציאה שלו היא ביט הסימן (סיין ביט) של ההפרש:', 'Y = A - B = A + ~B + 1', 'A < B  =  Y3',
     'המספרים ב-4 ביטים במשלים ל-2 (טוּז קומפלמנט). כל ספרה בתצוגה היא מספר אחד:', 'HEX5 = A     HEX4 = B', '@Q',
     'חשבו את ההפרש של 4 ביטים:', 'Y = A - B', '@A', 'שימו את התוצאה במתגים:', 'SW3..SW0 = Y', 'אחרי תשובה נכונה תופיע התוצאה בתצוגה:',
     'HEX0 = Y', 'לחצו לבדיקה על:', 'KEY0', '@H', 'הופכים את כל הביטים של המספר השני (לא של הראשון), מוסיפים 1, ומחברים למספר הראשון.',
     'שומרים רק את 4 הביטים הנמוכים. הנשא (קארי) החמישי נזרק.']
S_SLTSIGN_2 = [
    '@G', 'הספרות בתצוגה בבסיס 16:', HEXDIG, 'אותו משווה (קומפרטור). ההפרש שחישבתם מוצג:', 'HEX5 = A     HEX4 = B     HEX0 = Y', '@Q',
     'מה עונה המעגל: האם המספר הראשון קטן מהשני?', 'A < B  =  Y3', '@A', 'כן - הרימו את המתג. לא - השאירו אותו למטה:', 'SW4 = Y3',
     'אחרי תשובה נכונה תופיע התשובה של המעגל בתצוגה:', 'HEX1 = Y3', 'לחצו לבדיקה על:', 'KEY0', '@H',
     'ביט הסימן (סיין ביט) הוא הביט השמאלי של ההפרש.', 'ספרה בתצוגה מ-8 ומעלה פירושה שהביט השמאלי שלה הוא 1.']
# SUBTRACTER
S_SUBTRACTER_1 = [
    '@G', 'הספרות בתצוגה בבסיס 16:', HEXDIG, 'נתון מחסר (סאבטרקטור) של 4 ביטים במשלים ל-2 (טוּז קומפלמנט). המספר השני מוסתר:',
     'Y = A - B = A + ~B + 1', 'את הכניסה בוחרים במתגים, והיא מוצגת בתצוגה. היציאה מוצגת בנורות:', 'A = SW9..SW6 = HEX5', 'Y = LEDR3..LEDR0',
     '@Q', 'מצאו את המספר המוסתר:', 'B', '@A', 'שימו את המספר במתגים:', 'SW3..SW0 = B', 'אחרי תשובה נכונה הוא יופיע בתצוגה:', 'HEX0 = B',
     'לחצו לבדיקה על:', 'KEY0', '@H', 'בחרו כניסה שבה קל לחשב את ההפרש. כשהכניסה היא 0, היציאה היא המספר הנגדי של המספר המוסתר.',
     'את הנגדי במשלים ל-2 מוצאים כך: הופכים את כל הביטים, ואז מוסיפים 1.']
S_SUBTRACTER_2 = [
    '@G', 'הספרות בתצוגה בבסיס 16:', HEXDIG, 'אותו מחסר (סאבטרקטור). המספר המוסתר כבר מוצג:', 'HEX0 = B',
     'הנורות כבויות. בתצוגה נתונה יציאה רצויה:', 'HEX4 = T', '@Q', 'חשבו איזו כניסה תיתן את היציאה הזו:', 'A - B = T', '@A',
     'שימו את הכניסה במתגי התשובה:', 'SW3..SW0 = A', 'אחרי תשובה נכונה היא תופיע בתצוגה:', 'HEX1 = A', 'לחצו לבדיקה על:', 'KEY0', '@H',
     'אם ההפרש ידוע, הכניסה היא ההפרש ועוד המספר המוסתר. שומרים רק 4 ביטים:', 'A = T + B']
# NOBORROW
S_NOBORROW_1 = [
    '@G', 'הספרות בתצוגה בבסיס 16:', HEXDIG, 'נתון מחסר (סאבטרקטור) של 4 ביטים, בלי סימן. המספר השני מוסתר.',
     'רק הנשא (קארי) של המחסר מוצג:', 'A - B = A + ~B + 1', 'A = SW9..SW6 = HEX5', 'Cout = LEDR4', '@Q', 'מצאו את המספר המוסתר:', 'B', '@A',
     'שימו את המספר במתגים:', 'SW3..SW0 = B', 'אחרי תשובה נכונה הוא יופיע בתצוגה:', 'HEX0 = B', 'לחצו לבדיקה על:', 'KEY0', '@H',
     'עברו על הכניסות לפי הסדר, ובדקו באיזו כניסה הנורה משנה את מצבה.']
S_NOBORROW_2 = [
    '@G', 'הספרות בתצוגה בבסיס 16:', HEXDIG, 'אותו מחסר (סאבטרקטור). המספר המוסתר מוצג:', 'HEX0 = B', '@Q', 'מתי הנשא (קארי) דולק?', '@A',
     'השאירו את המספר המוסתר על המתגים:', 'SW3..SW0 = B',
     'ושימו לידו את הקוד של היחס:', 'SW5 SW4', 'A > B   -> 00', 'A >= B  -> 01', 'A < B   -> 10', 'A <= B  -> 11',
     'אחרי תשובה נכונה הקוד יופיע בתצוגה:', 'HEX1 = code', 'לחצו לבדיקה על:', 'KEY0', '@H',
     'בדקו מה הנורה עושה כשהכניסה שווה בדיוק למספר המוסתר.', 'כשאין לווה (בורו), ההפרש לא שלילי.']
# SUBBUG
S_SUBBUG_1 = [
    '@G', 'הספרות בתצוגה בבסיס 16:', HEXDIG, 'נתון מחסר (סאבטרקטור) של 4 ביטים במשלים ל-2 (טוּז קומפלמנט). אולי יש בו באג.',
     'Y = A - B = A + ~B + 1', 'HEX4 = B', 'A = SW9..SW6 = HEX5', 'Y = LEDR3..LEDR0', '@Q', 'בלי הלוח: מה התוצאה הנכונה כשהכניסה היא 0?',
     'Y = 0000 - B', '@A', 'שימו את התוצאה במתגים:', 'SW3..SW0 = Y', 'אחרי תשובה נכונה היא תופיע בתצוגה:', 'HEX0 = Y', 'לחצו לבדיקה על:',
     'KEY0', '@H', 'הופכים את כל הביטים של המספר השני, ואז מוסיפים 1.']
S_SUBBUG_2 = [
    '@G', 'הספרות בתצוגה בבסיס 16:', HEXDIG, 'אותו מחסר (סאבטרקטור). התוצאה הנכונה לכניסה 0 מוצגת:', 'HEX4 = B     HEX0 = 0000 - B', '@Q',
     'שימו כניסות במתגי הכניסה, והשוו את הנורות לחשבון שלכם. מה הבאג?', '@A', 'שימו במתגים את הקוד של הבאג:', 'SW2 SW1 SW0',
     'correct                  -> 000', 'missing +1               -> 001', 'bit 0 of B not inverted  -> 010',
     'bit 1 of B not inverted  -> 011', 'bit 2 of B not inverted  -> 100', 'bit 3 of B not inverted  -> 101',
     'אחרי תשובה נכונה הקוד יופיע בתצוגה:', 'HEX1 = code', 'לחצו לבדיקה על:', 'KEY0', '@H', 'חשבו בכמה התוצאה של הלוח רחוקה מהתוצאה הנכונה.',
     'בלי ה-1 היא קטנה ב-1. ביט שלא מתהפך משנה אותה בערך של הביט.']
# EQBUG
S_EQBUG_1 = [
    '@G', 'הספרות בתצוגה בבסיס 16:', HEXDIG, 'נתון משווה שוויון (אקווליטי קומפרטור) בין הכניסה לבין מספר מוסתר. הנורה דולקת כשהם שווים.',
     'אבל ביט אחד לא מחובר להשוואה, ולכן בדיוק שתי כניסות מדליקות את הנורה.', 'A = SW9..SW6 = HEX5', 'A == B  =  LEDR0', '@Q',
     'מצאו את שתי הכניסות שמדליקות את הנורה. מה הקטנה מביניהן?', '@A', 'שימו אותה במתגים:', 'SW3..SW0', 'אחרי תשובה נכונה היא תופיע בתצוגה:',
     'HEX0', 'לחצו לבדיקה על:', 'KEY0']
S_EQBUG_2 = [
    '@G', 'הספרות בתצוגה בבסיס 16:', HEXDIG, 'אותו משווה שוויון (אקווליטי קומפרטור). הכניסה הקטנה שמדליקה את הנורה מוצגת:', 'HEX0', '@Q',
     'איזה ביט לא מחובר להשוואה? ביט 0 הוא הביט הימני.', '@A', 'שימו במתגים את מספר הביט:', 'SW1 SW0', 'bit 0 -> 00', 'bit 1 -> 01',
     'bit 2 -> 10', 'bit 3 -> 11', 'אחרי תשובה נכונה הוא יופיע בתצוגה:', 'HEX1', 'לחצו לבדיקה על:', 'KEY0', '@H',
     'שתי הכניסות שונות זו מזו בביט אחד בדיוק.']
# COMPARE3
S_COMPARE3_1 = [
    '@G', 'הספרות בתצוגה בבסיס 16:', HEXDIG, 'נתון משווה (קומפרטור) בלי סימן בין הכניסה לבין מספר מוסתר.',
     'יש לו שלוש יציאות על שלוש נורות, בסדר נסתר:', 'A == B     A < B     A > B', 'A = SW9..SW6 = HEX5', 'LEDR2 LEDR1 LEDR0', '@Q',
     'איזו נורה מראה את היציאה הזו?', 'A < B', '@A', 'שימו במתגים את הקוד של הנורה:', 'SW1 SW0', 'LEDR0 -> 00', 'LEDR1 -> 01', 'LEDR2 -> 10',
     'אחרי תשובה נכונה מספר הנורה יופיע בתצוגה:', 'HEX0', 'לחצו לבדיקה על:', 'KEY0', '@H',
     'עברו על הכניסות מהקטנה לגדולה. איזו נורה דולקת בהתחלה וכבה בהמשך?']
S_COMPARE3_2 = [
    '@G', 'הספרות בתצוגה בבסיס 16:', HEXDIG, 'אותו משווה (קומפרטור). מספר נורת הקטן-מ מוצג:', 'HEX0', '@Q',
     'מצאו את המספר המוסתר בעזרת נורת הקטן-מ בלבד, ואז בדקו בנורה של השוויון.', 'B', '@A', 'שימו את המספר במתגים:', 'SW3..SW0 = B',
     'אחרי תשובה נכונה הוא יופיע בתצוגה:', 'HEX1 = B', 'לחצו לבדיקה על:', 'KEY0', '@H',
     'המספר המוסתר הוא הכניסה הראשונה שבה נורת הקטן-מ כבר כבויה.']
# MINMAX
S_MINMAX_1 = [
    '@G', 'הספרות בתצוגה בבסיס 16:', HEXDIG, 'נתון משווה (קומפרטור) ובורר (מולטיפלקסר), בלי סימן. המספר השני מוסתר.',
     'בלוח אחד משני המעגלים האלה:', 'y = (A < B) ? A : B', 'y = (A < B) ? B : A', 'A = SW9..SW6 = HEX5', 'y = LEDR3..LEDR0', '@Q',
     'מה המעגל מחשב, ומה המספר המוסתר?', '@A', 'שימו את שתי התשובות יחד:', 'SW4:      min -> 0     max -> 1', 'SW3..SW0 = B',
     'אחרי תשובה נכונה הן יופיעו בתצוגה:', 'HEX1 = SW4     HEX0 = B', 'לחצו לבדיקה על:', 'KEY0', '@H',
     'השוו את היציאה לכניסה בכניסה קטנה ובכניסה גדולה.', 'בכניסות שבהן היציאה שונה מהכניסה, הבורר (מולטיפלקסר) מעביר את המספר השני.']
# LTWIRING
S_LTWIRING_1 = [
    '@G', 'הספרות בתצוגה בבסיס 16:', HEXDIG, 'נתון מודול משווה (קומפרטור) קטן-מ, בלי סימן:', 'lt(x, y) = (x < y)',
     'כל נורה מחוברת למופע (אינסטנס) אחר של המודול, אולי דרך מהפך (אינוורטר).', 'HEX4 = B', 'A = SW9..SW6 = HEX5', 'LEDR0     LEDR1', '@Q',
     'איזה יחס מראה הנורה הזו?', 'LEDR0', '@A', 'שימו במתגים את הקוד של היחס:', 'SW1 SW0', 'A < B  -> 00', 'A > B  -> 01', 'A >= B -> 10',
     'A <= B -> 11', 'אחרי תשובה נכונה הקוד יופיע בתצוגה:', 'HEX0 = code', 'לחצו לבדיקה על:', 'KEY0', '@H',
     'בדקו כניסה קטנה מהמספר שבתצוגה, כניסה גדולה ממנו, וכניסה ששווה לו.']
S_LTWIRING_2 = [
    '@G', 'הספרות בתצוגה בבסיס 16:', HEXDIG, 'אותו מודול משווה (קומפרטור). הנורה השנייה מחוברת למופע (אינסטנס) אחר:', 'lt(x, y) = (x < y)',
     'HEX4 = B     LEDR1', '@Q', 'איזה מופע מחובר לנורה הזו?', '@A', 'שימו במתגים את הקוד של המופע:', 'SW1 SW0', 'lt(B, A)  -> 00',
     '~lt(A, B) -> 01', 'lt(A, B)  -> 10', '~lt(B, A) -> 11', 'אחרי תשובה נכונה הקוד יופיע בתצוגה:', 'HEX1 = code', 'לחצו לבדיקה על:',
     'KEY0', '@H', 'מצאו קודם איזה יחס הנורה מראה, כמו בשלב הקודם.',
     'החלפת הסדר של הכניסות הופכת את כיוון היחס, ומהפך (אינוורטר) הופך את התוצאה.']
# SIGNEDCMP
S_SIGNEDCMP_1 = [
    '@G', 'הספרות בתצוגה בבסיס 16:', HEXDIG, 'נתון משווה (קומפרטור) קטן-מ בין הכניסה לבין מספר מוסתר.',
     'לא ידוע אם ההשוואה היא עם סימן, במשלים ל-2 (טוּז קומפלמנט), או בלי סימן.', 'A = SW9..SW6 = HEX5', 'A < B  =  LEDR0', '@Q',
     'איזו השוואה זו, ומה המספר המוסתר?', '@A', 'שימו את שתי התשובות יחד:', 'SW4:      unsigned -> 0     signed -> 1', 'SW3..SW0 = B',
     'אחרי תשובה נכונה הן יופיעו בתצוגה:', 'HEX1 = SW4     HEX0 = B', 'לחצו לבדיקה על:', 'KEY0', '@H',
     'בלי סימן, הכניסה 0000 היא הקטנה ביותר. עם סימן, הכניסה 1000 היא הקטנה ביותר.', 'בדקו מה הנורה עושה בכל אחת מהן.']
# SLT
S_SLT_1 = [
    '@G', 'הספרות בתצוגה בבסיס 16:', HEXDIG, 'נתון משווה (קומפרטור) קטן-מ עם סימן, במשלים ל-2 (טוּז קומפלמנט), בין הכניסה לבין מספר מוסתר.',
     'A < B  if  A - B < 0', 'אולי המשווה בודק רק את ביט הסימן (סיין ביט) של ההפרש. אז הוא טועה כשיש גלישה (אוברפלו).',
     'A = SW9..SW6 = HEX5', 'A < B  =  LEDR0', '@Q', 'בכמה כניסות מתוך 16 המשווה טועה? אם הוא אף פעם לא טועה, התשובה היא 0.', '@A',
     'שימו את המספר במתגים:', 'SW3..SW0', 'אחרי תשובה נכונה הוא יופיע בתצוגה:', 'HEX0', 'לחצו לבדיקה על:', 'KEY0', '@H',
     'עברו על הכניסות מהקטנה לגדולה עם סימן:', 'A = 1000, 1001, ... , 1111, 0000, ... , 0111',
     'במשווה נכון הנורה דולקת ברצף אחד מההתחלה, ואחרי שכבתה היא לא נדלקת שוב.', 'כל כניסה ששוברת את הרצף היא טעות.']
# CARRYOVF
S_CARRYOVF_1 = [
    '@G', 'הספרות בתצוגה בבסיס 16:', HEXDIG, 'נתון מחבר (אדר) של 4 ביטים:', 'S = A + B', 'בתצוגה שני המספרים, כל ספרה היא מספר של 4 ביטים:',
     'HEX5 = A     HEX4 = B', '@Q', 'חשבו את הסכום של 4 ביטים:', 'S', '@A', 'שימו את התוצאה במתגים:', 'SW3..SW0 = S',
     'אחרי תשובה נכונה היא תופיע בתצוגה:', 'HEX0 = S', 'לחצו לבדיקה על:', 'KEY0', '@H', 'חברו ביט אחרי ביט מימין לשמאל. שומרים רק 4 ביטים.']
S_CARRYOVF_2 = [
    '@G', 'הספרות בתצוגה בבסיס 16:', HEXDIG, 'אותו חיבור. הסכום שחישבתם מוצג:', 'HEX5 = A     HEX4 = B     HEX0 = S',
     'הנשא (קארי) הוא הביט החמישי של החיבור. הוא אומר אם הסכום נכון בלי סימן.',
     'הגלישה (אוברפלו) אומרת אם הסכום לא נכון עם סימן, במשלים ל-2 (טוּז קומפלמנט).', 'Cout     V', '@Q', 'האם יש נשא? האם יש גלישה?', '@A',
     'כן - הרימו את המתג. לא - השאירו אותו למטה:', 'SW5 = Cout     SW4 = V', 'אחרי תשובה נכונה הן יופיעו בתצוגה:',
     'HEX1 = Cout     HEX2 = V', 'לחצו לבדיקה על:', 'KEY0', '@H', 'נשא: האם הסכום בלי סימן גדול מ-15?',
     'גלישה: שני המספרים באותו סימן, והסכום בסימן ההפוך.']

# ================================================================ the circuits (copied from gen_w9.py: gen_w9 imports this file)
def race(p):					# p = (N, tpg, tpg_block, tAND_OR, tFA, tpg_prefix, tXOR)
    n, tpg, tpgb, tao, tfa, tpp, txor = p
    tr = n * tfa
    tc = tpg + tpgb + (n // 4 - 1) * tao + 4 * tfa
    tp = tpg + int(math.log2(n)) * tpp + txor
    return tr, tc, tp
def _race_variants(seed, per):			# each adder the single fastest in per variants; every delay < 256 (SW7..SW0)
    r, out, cnt_ = random.Random(seed), [], [0, 0, 0]
    while min(cnt_) < per:
        p = (r.choice((4, 8, 16, 32)),) + tuple(r.randint(1, 9) for _ in range(6))
        t = race(p)
        w = t.index(min(t))
        if max(t) >= 256 or sorted(t)[0] == sorted(t)[1] or cnt_[w] >= per or p in out:
            continue
        out.append(p)
        cnt_[w] += 1
    return out
def rpage(p, x):				# the three data pages: x = SW9 SW8
    if x & 2:
        return [p[1], p[2], p[3]]		# page 2: tpg tpg_block tAND_OR
    if x & 1:
        return [p[5], p[6], 0]			# page 3: tpg_prefix tXOR
    return [p[0] // 10, p[0] % 10, p[4]]	# page 1: N (decimal) tFA
def sv(x):
    return x - 16 if x & 8 else x
def c3(k, a, b):
    return [int(a == b), int(a < b), int(a > b)][k]
def slt(p, a):
    b, ok = p
    if ok:
        return int(sv(a) < sv(b))
    return ((a - b) & 15) >> 3			# the naive version: the sign of A - B (wrong on overflow)
def slt_wrong(p):
    return sum(slt(p, a) != int(sv(a) < sv(p[0])) for a in range(16))
def sb_y(p, a):
    b, bug = p
    nb = ~b & 15
    cin = 0 if bug == 1 else 1
    if bug >= 2:
        nb ^= 1 << (bug - 2)
    return (a + nb + cin) & 15
SBN = ["correct", "missing +1", "bit 0 of B not inverted", "bit 1 of B not inverted", "bit 2 of B not inverted", "bit 3 of B not inverted"]
def mm(p, a):
    b, mx = p
    return (b if a < b else a) if mx else (a if a < b else b)
LTW = ["lt(A, B)", "lt(B, A)", "~lt(A, B)", "~lt(B, A)"]	# the wirings (p[1]), in the order of the step-1 relations
LTN = ["lt(B, A)", "~lt(A, B)", "lt(A, B)", "~lt(B, A)"]	# the step-2 list (another order)
def ltw(p, a, w=None):
    b = p[0]
    w = p[1] if w is None else w
    return [int(a < b), int(b < a), int(not a < b), int(not b < a)][w]
def ovf(a, b):
    s = (a + b) & 15
    return int((a & 8) == (b & 8) and (s & 8) != (a & 8))
def bits4(v):
    return [(v >> i) & 1 for i in range(4)]
NOLED = "no input switches, the LEDs are off"
ECHO = {5: [9, 8, 7, 6]}
IN4 = [9, 8, 7, 6]

# ================================================================ the questions
QS = []

# Q33: the race; three data pages (SW9 / SW8), the three delays, the winner, and the hardware cost
VRC = _race_variants(97, 66)			# 198 variants: ripple, CLA and prefix each fastest in 66
QS.append(tq("ADDERRACE", "מרוץ המחברים", VRC, n=3, inputs=[9, 8], data=lambda p, k, x: rpage(p, x),
    reveal={1: ([2, 1, 0], 0, 8, "dec"), 2: ([2, 1, 0], 0, 8, "dec"), 3: ([2, 1, 0], 0, 8, "dec"),
            4: ([2, 1, 0], 0, 2, "dec"), 5: ([2, 1, 0], 0, 1, "dec")},
    describe=lambda p: "N %d: ripple %d CLA %d prefix %d" % ((p[0],) + race(p)),
    B=["page 1 (SW9, SW8 down):   HEX5 HEX4 = N (decimal)     HEX3 = tFA",
       "page 2 (SW9 up):   HEX5 = tpg     HEX4 = tpg_block     HEX3 = tAND_OR",
       "page 3 (SW8 up, SW9 down):   HEX5 = tpg_prefix     HEX4 = tXOR     HEX3 = 0",
       "answer:   SW7..SW0 (steps 1-3), SW1 SW0 (step 4), SW0 (step 5)",
       "after a right answer:   HEX2 HEX1 HEX0 = the delay in decimal, then the winner's code, then 1/0", "the LEDs are off"],
    steps=[(S_ADDERRACE_1, lambda q, p: (race(p)[0], 0xFF)),
           (S_ADDERRACE_2, lambda q, p: (race(p)[2], 0xFF)),
           (S_ADDERRACE_3, lambda q, p: (race(p)[1], 0xFF)),
           (S_ADDERRACE_4, lambda q, p: (race(p).index(min(race(p))), 0x3)),
           (S_ADDERRACE_5, lambda q, p: (int(race(p).index(min(race(p))) != 0), 0x1))]))

# Q34: the subtracter of the slide in three steps: ~B, A + ~B (the forgotten 1), A - B
VNB = balanced([(a, b) for a in range(16) for b in range(16)], lambda p: (p[0] - p[1]) & 15, 200, 83)
QS.append(tq("SUBNOTB", "המחסר מהשקף", VNB, n=2, data=lambda p, k, x: list(p),
    reveal={1: ([0], 0, 4, "hex"), 2: ([1], 0, 4, "hex"), 3: ([2], 0, 4, "hex")},
    describe=lambda p: f"{p[0]} - {p[1]}: ~B {~p[1] & 15:X}, A + ~B {(p[0] + (~p[1] & 15)) & 15:X}, Y {(p[0] - p[1]) & 15:X}",
    B=["display:   HEX5 = A     HEX4 = B", "answer:   SW3..SW0 in every step",
       "after a right answer:   HEX0 = ~B     HEX1 = A + ~B     HEX2 = Y = A - B", NOLED],
    steps=[(S_SUBNOTB_1, lambda q, p: (~p[1] & 15, 0xF)),
           (S_SUBNOTB_2, lambda q, p: ((p[0] + (~p[1] & 15)) & 15, 0xF)),
           (S_SUBNOTB_3, lambda q, p: ((p[0] - p[1]) & 15, 0xF))]))

# Q35: the equality comparator of the slide, B hidden; the XNOR lamps are data (the Equal lamp is gone)
QS.append(tq("EQXNOR", "משווה השוויון מהשקף", list(range(16)), inputs=IN4, echo=ECHO,
    nleds=4, leds=lambda b, k, a: bits4(~(a ^ b) & 15),
    reveal={1: ([0], 0, 4, "hex"), 2: ([1], 0, 4, "hex")}, describe=lambda b: f"B = {b:04b}, only X0: A = {b ^ 14:04b}",
    B=["switches:   A = SW9..SW6 (HEX5)", "lamps:   X3..X0 = LEDR3..LEDR0", "answer:   SW3..SW0",
       "after a right answer:   HEX0 = B     HEX1 = the A that lights only X0"],
    steps=[(S_EQXNOR_1, lambda q, b: (b, 0xF)),
           (S_EQXNOR_2, lambda q, b: (b ^ 14, 0xF))]))

# Q38: the XNOR of each bit, A and B on the display; X3..X0, then how many bits are equal
VEC = balanced([(a, b) for a in range(16) for b in range(16)], lambda p: 4 - bin(p[0] ^ p[1]).count("1"), 200, 90)
QS.append(tq("EQCOUNT", "משווה השוויון: כמה ביטים שווים", VEC, n=2, data=lambda p, k, x: list(p),
    reveal={1: ([0], 0, 4, "hex"), 2: ([1], 0, 3, "hex")},
    describe=lambda p: f"A {p[0]:04b} B {p[1]:04b}: X {~(p[0] ^ p[1]) & 15:04b}",
    B=["display:   HEX5 = A     HEX4 = B", "answer:   SW3..SW0 = X3..X0, then SW2..SW0 = count",
       "after a right answer:   HEX0 = X3..X0     HEX1 = count", NOLED],
    steps=[(S_EQCOUNT_1, lambda q, p: (~(p[0] ^ p[1]) & 15, 0xF)),
           (S_EQCOUNT_2, lambda q, p: (4 - bin(p[0] ^ p[1]).count("1"), 0x7))]))

# Q39: signed less-than = the sign bit of A - B; A and B on the display
VSS = balanced([(a, b) for a in range(16) for b in range(16)], lambda p: (p[0] - p[1]) & 15, 200, 91)
QS.append(tq("SLTSIGN", "קטן-מ מהשקף: ביט הסימן", VSS, n=2, data=lambda p, k, x: list(p),
    reveal={1: ([0], 0, 4, "hex"), 2: ([1], 4, 1, "hex")},
    describe=lambda p: f"{p[0]:04b} - {p[1]:04b} = {(p[0] - p[1]) & 15:04b}",
    B=["display:   HEX5 = A     HEX4 = B", "answer:   SW3..SW0 = Y, then SW4 = Y3",
       "after a right answer:   HEX0 = Y     HEX1 = Y3", NOLED],
    steps=[(S_SLTSIGN_1, lambda q, p: ((p[0] - p[1]) & 15, 0xF)),
           (S_SLTSIGN_2, lambda q, p: ((((p[0] - p[1]) >> 3) & 1) << 4, 0x10))]))

# Q40: a subtracter with a hidden B: find B from the LEDs (step 1), then the input for a given T (LEDs off, HEX4 = T)
VSB = balanced([(b, t) for b in range(1, 16) for t in range(16)], lambda p: (p[0] + p[1]) & 15, 64, 100)
QS.append(tq("SUBTRACTER", "מחסר עם מספר מוסתר", VSB, inputs=IN4, n=2, bystep=True,
    data=lambda p, k, x: [x, 0 if k == 1 else p[1]],
    nleds=4, leds=lambda p, k, a: bits4((a - p[0]) & 15) if k == 1 else [0, 0, 0, 0],
    reveal={1: ([0], 0, 4, "hex"), 2: ([1], 0, 4, "hex")},
    describe=lambda p: f"B = {p[0]}, T = {p[1]}: A = {(p[0] + p[1]) & 15}",
    B=["switches:   A = SW9..SW6 (HEX5)", "lamps:   Y = A - B = LEDR3..LEDR0 (step 1; off in step 2)",
       "display:   HEX4 = 0 (step 1), T (step 2)", "answer:   SW3..SW0",
       "after a right answer:   HEX0 = B     HEX1 = A = T + B"],
    steps=[(S_SUBTRACTER_1, lambda q, p: (p[0], 0xF)),
           (S_SUBTRACTER_2, lambda q, p: ((p[0] + p[1]) & 15, 0xF))]))

# Q41: the carry out of a subtracter = no borrow (A >= B); B, then the relation (code 01) next to B
QS.append(tq("NOBORROW", "הנשא של המחסר", list(range(1, 16)), inputs=IN4, echo=ECHO,
    nleds=5, leds=lambda b, k, a: [0, 0, 0, 0, ((a + (~b & 15) + 1) >> 4) & 1],
    reveal={1: ([0], 0, 4, "hex"), 2: ([1], 4, 2, "hex")}, describe=lambda b: f"B = {b}: Cout = 1 when A >= B",
    B=["switches:   A = SW9..SW6 (HEX5)", "lamp:   Cout = LEDR4", "answer:   SW3..SW0 = B, then SW5 SW4 = 01 with B kept",
       "after a right answer:   HEX0 = B     HEX1 = the code"],
    steps=[(S_NOBORROW_1, lambda q, b: (b, 0xF)),
           (S_NOBORROW_2, lambda q, b: ((1 << 4) | b, 0x3F))]))

# Q42: a subtracter with a bug; 0 - B, then the bug
VSG = [(b, bug) for b in range(1, 16) for bug in range(6) if bug < 2 or (b >> (bug - 2)) & 1]
# only variants with one right answer: no other bug gives the same table for this B
VSG = [p for p in VSG if all(tuple(sb_y(p, a) for a in range(16)) != tuple(sb_y((p[0], g), a) for a in range(16)) for g in range(6) if g != p[1])]
VSG = balanced(VSG, lambda p: p[1], len(VSG), 98)
QS.append(tq("SUBBUG", "מחסר עם באג", VSG, inputs=IN4, n=2, data=lambda p, k, x: [x, p[0]],
    nleds=4, leds=lambda p, k, a: bits4(sb_y(p, a)),
    reveal={1: ([0], 0, 4, "hex"), 2: ([1], 0, 3, "hex")}, describe=lambda p: f"B = {p[0]}, {SBN[p[1]]}",
    B=["switches:   A = SW9..SW6 (HEX5)", "display:   HEX4 = B", "lamps:   Y = LEDR3..LEDR0 (maybe wrong)",
       "answer:   SW3..SW0 = 0 - B, then SW2..SW0 = the bug", "after a right answer:   HEX0 = 0 - B     HEX1 = the bug"],
    steps=[(S_SUBBUG_1, lambda q, p: ((-p[0]) & 15, 0xF)),
           (S_SUBBUG_2, lambda q, p: (p[1], 0x7))]))

# Q43: an equality comparator with one bit not compared; the smaller of the two inputs, then the bit
VEQ = [(b, k) for b in range(16) for k in range(4)]
QS.append(tq("EQBUG", "משווה עם באג", VEQ, inputs=IN4, echo=ECHO,
    nleds=1, leds=lambda p, k, a: [int(((a ^ p[0]) & ~(1 << p[1]) & 15) == 0)],
    reveal={1: ([0], 0, 4, "hex"), 2: ([1], 0, 2, "hex")},
    describe=lambda p: f"B = {p[0]:04b}, bit {p[1]} not compared: A = {min(p[0], p[0] ^ (1 << p[1])):X} or {max(p[0], p[0] ^ (1 << p[1])):X}",
    B=["switches:   A = SW9..SW6 (HEX5)", "lamp:   A == B = LEDR0", "answer:   SW3..SW0 = the smaller input, then SW1 SW0 = the bit",
       "after a right answer:   HEX0 = the smaller input     HEX1 = the bit"],
    steps=[(S_EQBUG_1, lambda q, p: (min(p[0], p[0] ^ (1 << p[1])), 0xF)),
           (S_EQBUG_2, lambda q, p: (p[1], 0x3))]))

# Q44: a comparator with three outputs in a hidden order; which lamp is A < B, then B
VC3 = [(b, perm) for b in range(1, 15) for perm in itertools.permutations(range(3))]
VC3 = random.Random(95).sample(VC3, len(VC3))
QS.append(tq("COMPARE3", "משווה עם שלוש יציאות", VC3, inputs=IN4, echo=ECHO,
    nleds=3, leds=lambda p, k, a: [c3(p[1][i], a, p[0]) for i in range(3)],
    reveal={1: ([0], 0, 2, "hex"), 2: ([1], 0, 4, "hex")},
    describe=lambda p: f"B = {p[0]}; " + " ".join(f"LEDR{i}={['==', '<', '>'][p[1][i]]}" for i in range(3)),
    B=["switches:   A = SW9..SW6 (HEX5)", "lamps:   LEDR2 LEDR1 LEDR0 = A == B, A < B, A > B in a hidden order",
       "answer:   SW1 SW0 = the A < B lamp, then SW3..SW0 = B", "after a right answer:   HEX0 = the lamp     HEX1 = B"],
    steps=[(S_COMPARE3_1, lambda q, p: (p[1].index(1), 0x3)),
           (S_COMPARE3_2, lambda q, p: (p[0], 0xF))]))

# Q45: min or max with a hidden B, one paired answer
VMM = [(b, mx) for b in range(1, 15) for mx in range(2)]
VMM = random.Random(101).sample(VMM, len(VMM))
QS.append(tq("MINMAX", "משווה ובורר: מינימום או מקסימום", VMM, inputs=IN4, echo=ECHO,
    nleds=4, leds=lambda p, k, a: bits4(mm(p, a)),
    reveal={1: ([1, 0], 0, 5, "hex")}, describe=lambda p: f"{'max' if p[1] else 'min'}(A, {p[0]})",
    B=["switches:   A = SW9..SW6 (HEX5)", "lamps:   y = LEDR3..LEDR0", "answer:   SW4 = min 0 / max 1     SW3..SW0 = B",
       "after a right answer:   HEX1 = SW4     HEX0 = B"],
    steps=[(S_MINMAX_1, lambda q, p: ((p[1] << 4) | p[0], 0x1F))]))

# Q46: four instances of one less-than module; which relation is LEDR0, which instance is LEDR1
VLT = [(b, w, w2) for b in range(1, 15) for w in range(4) for w2 in range(4) if w2 != w]
VLT = random.Random(99).sample(VLT, len(VLT))
QS.append(tq("LTWIRING", "ארבעה מופעים של משווה קטן-מ", VLT, inputs=IN4, n=2, data=lambda p, k, x: [x, p[0]],
    nleds=2, leds=lambda p, k, a: [ltw(p, a), ltw(p, a, p[2])],
    reveal={1: ([0], 0, 2, "hex"), 2: ([1], 0, 2, "hex")},
    describe=lambda p: f"B = {p[0]}, LEDR0 = {LTW[p[1]]}, LEDR1 = {LTW[p[2]]}",
    B=["switches:   A = SW9..SW6 (HEX5)", "display:   HEX4 = B", "lamps:   LEDR0, LEDR1 = two instances of lt",
       "answer:   SW1 SW0", "after a right answer:   HEX0 = the relation code     HEX1 = the instance code"],
    steps=[(S_LTWIRING_1, lambda q, p: (p[1], 0x3)),
           (S_LTWIRING_2, lambda q, p: (LTN.index(LTW[p[2]]), 0x3))]))

# Q47: signed or unsigned less-than with a hidden B, one paired answer
VSU = [(b, sg) for b in range(1, 15) for sg in range(2) if (b, sg) != (8, 1)]	# signed -8: the lamp never lights, as unsigned 0
VSU = random.Random(102).sample(VSU, len(VSU))
QS.append(tq("SIGNEDCMP", "השוואה עם סימן או בלי", VSU, inputs=IN4, echo=ECHO,
    nleds=1, leds=lambda p, k, a: [int(sv(a) < sv(p[0])) if p[1] else int(a < p[0])],
    reveal={1: ([1, 0], 0, 5, "hex")}, describe=lambda p: f"A < {p[0]:04b} {'signed' if p[1] else 'unsigned'}",
    B=["switches:   A = SW9..SW6 (HEX5)", "lamp:   A < B = LEDR0", "answer:   SW4 = unsigned 0 / signed 1     SW3..SW0 = B",
       "after a right answer:   HEX1 = SW4     HEX0 = B"],
    steps=[(S_SIGNEDCMP_1, lambda q, p: ((p[1] << 4) | p[0], 0x1F))]))

# Q48: signed less-than, maybe only the sign of A - B; how many of the 16 inputs are wrong (0 = correct)
_bug = [(b, 0) for b in range(16) if slt_wrong((b, 0))]		# 15 buggy comparators (B = 0 never overflows)
_ok = [(b, 1) for b in random.Random(103).sample(range(16), 4)]	# and 4 correct ones
VSL = random.Random(104).sample(_bug + _ok, len(_bug) + len(_ok))
QS.append(tq("SLT", "קטן-מ עם סימן: האם יש באג גלישה?", VSL, inputs=IN4, echo=ECHO,
    nleds=1, leds=lambda p, k, a: [slt(p, a)],
    reveal={1: ([0], 0, 4, "hex")},
    describe=lambda p: f"B = {p[0]:04b}, {'correct' if p[1] else 'sign of A-B (overflow bug)'}: {slt_wrong(p)} wrong",
    B=["switches:   A = SW9..SW6 (HEX5)", "lamp:   A < B = LEDR0 (signed, maybe the overflow bug)",
       "answer:   SW3..SW0 = how many inputs are wrong", "after a right answer:   HEX0 = the count"],
    steps=[(S_SLT_1, lambda q, p: (slt_wrong(p), 0xF))]))

# N1 (slide 38): carry and overflow of the same 4-bit addition; S, then Cout (SW4) and V (SW8)
VCO = balanced([(a, b) for a in range(16) for b in range(16)], lambda p: ((p[0] + p[1]) >> 4, ovf(*p)), 112, 105)	# 28 per (Cout, V): (0, 1) has only 28 pairs
QS.append(tq("CARRYOVF", "נשא מול גלישה באותו חיבור", VCO, n=2, data=lambda p, k, x: list(p),
    reveal={1: ([0], 0, 4, "hex"), 2: [([1], 5, 1, "hex"), ([2], 4, 1, "hex")]},
    describe=lambda p: f"{p[0]:X} + {p[1]:X} = {(p[0] + p[1]) & 15:X}: Cout {(p[0] + p[1]) >> 4} V {ovf(*p)}",
    B=["display:   HEX5 = A     HEX4 = B", "answer:   SW3..SW0 = S, then SW5 = Cout     SW4 = V",
       "after a right answer:   HEX0 = S     HEX1 = Cout     HEX2 = V", NOLED],
    steps=[(S_CARRYOVF_1, lambda q, p: ((p[0] + p[1]) & 15, 0xF)),
           (S_CARRYOVF_2, lambda q, p: ((((p[0] + p[1]) >> 4) << 5) | (ovf(*p) << 4), 0x30))]))
