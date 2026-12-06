"""مولّد تلقائياً — مكتبة simple_equ لـ APL.

مكتبة algebra للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية algebra، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SIMPLE_EQU_FUNCS = {
    "الجيبرا_الجيبرا_باسيك_كوادراتيك": "algebra.algebra.basic_quadratic",
    "الجيبرا_الجيبرا_باسيك_كوبيك": "algebra.algebra.basic_qubic",
    "الجيبرا_الجيبرا_باسيك_لينير": "algebra.algebra.basic_linear",
    "الجيبرا_الجيبرا_بوير": "algebra.algebra.power",
    "الجيبرا_الجيبرا_جكد": "algebra.algebra.gcd",
    "الجيبرا_الجيبرا_سقرت": "algebra.algebra.sqrt",
    "الجيبرا_الجيبرا_فاكتوريال": "algebra.algebra.factorial",
    "الجيبرا_الجيبرا_كبرت": "algebra.algebra.cbrt",
    "الجيبرا_الجيبرا_هل_ديفيسيبل": "algebra.algebra.is_divisible",
    "الجيبرا_كماث_أضف": "algebra.cmath.add",
    "الجيبرا_كماث_سوب": "algebra.cmath.sub",
    "الجيبرا_كماث_كومبليكس_نوم": "algebra.cmath.complex_num",
    "الجيبرا_كماث_ماجنيتود": "algebra.cmath.magnitude",
    "الجيبرا_كماث_مول": "algebra.cmath.mul",
}

SIMPLE_EQU_CONSTS = {
    "الجيبرا_PI": "algebra.PI",
    "الجيبرا_كونستانتس_PI": "algebra.constants.PI",
}

IMPORT_MODULES = ['algebra', 'algebra.algebra', 'algebra.cmath', 'algebra.constants']
IMPORT_CHECK = r"(?<![\w.])(?:algebra)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SIMPLE_EQU_HELP = [
    "# simple_equ - مكتبة algebra للغة APL",
]

_SIMPLE_EQU_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _simple_equ_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SIMPLE_EQU_CONSTS:
        return SIMPLE_EQU_CONSTS[word]
    if word in SIMPLE_EQU_FUNCS:
        return SIMPLE_EQU_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SIMPLE_EQU_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SIMPLE_EQU_TOKEN.sub(_simple_equ_replace, text)
