"""مولّد تلقائياً — مكتبة bottlenose لـ APL.

مكتبة bottlenose للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية bottlenose، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

BOTTLENOSE_FUNCS = {
    "بوتل_نوز_ابي_امازون": "bottlenose.api.Amazon",
    "بوتل_نوز_ابي_امازون_استدعاء": "bottlenose.api.AmazonCall",
    "بوتل_نوز_ابي_امازون_استدعاء_ابي_ورل": "bottlenose.api.AmazonCall.api_url",
    "بوتل_نوز_ابي_امازون_استدعاء_ذاكرة_مؤقتة_ورل": "bottlenose.api.AmazonCall.cache_url",
    "بوتل_نوز_ابي_امازون_استدعاء_سيجنيد_ريكويست": "bottlenose.api.AmazonCall.signed_request",
    "بوتل_نوز_ابي_امازون_خطأ": "bottlenose.api.AmazonError",
}

BOTTLENOSE_CONSTS = {
}

IMPORT_MODULES = ['bottlenose', 'bottlenose.api']
IMPORT_CHECK = r"(?<![\w.])(?:bottlenose)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

BOTTLENOSE_HELP = [
    "# bottlenose - مكتبة bottlenose للغة APL",
]

_BOTTLENOSE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _bottlenose_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in BOTTLENOSE_CONSTS:
        return BOTTLENOSE_CONSTS[word]
    if word in BOTTLENOSE_FUNCS:
        return BOTTLENOSE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def BOTTLENOSE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _BOTTLENOSE_TOKEN.sub(_bottlenose_replace, text)
