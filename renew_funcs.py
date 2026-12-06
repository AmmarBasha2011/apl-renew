"""مولّد تلقائياً — مكتبة renew لـ APL.

مكتبة renew للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية renew، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

RENEW_FUNCS = {
    "رينيو_ريبرودوكتيون": "renew.reproduction",
    "رينيو_سيرياليز": "renew.serialize",
    "رينيو_سيرياليز_ين_وردير": "renew.serialize_in_order",
    "رينيو_مولد": "renew.Mold",
    "رينيو_مولد_ديسباتش_ريبر": "renew.Mold.dispatch_repr",
    "رينيو_مولد_ماك_بي_يمبورت": "renew.Mold.make_py_import",
}

RENEW_CONSTS = {
}

IMPORT_MODULES = ['renew']
IMPORT_CHECK = r"(?<![\w.])(?:renew)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

RENEW_HELP = [
    "# renew - مكتبة renew للغة APL",
]

_RENEW_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _renew_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in RENEW_CONSTS:
        return RENEW_CONSTS[word]
    if word in RENEW_FUNCS:
        return RENEW_FUNCS[word] + (open_paren or "")
    return match.group(0)


def RENEW_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _RENEW_TOKEN.sub(_renew_replace, text)
