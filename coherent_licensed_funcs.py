"""مولّد تلقائياً — مكتبة coherent_licensed لـ APL.

مكتبة coherent للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية coherent، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

COHERENT_LICENSED_FUNCS = {
    "كوهيرينت_ليسينسيد_ريسولف": "coherent.licensed.resolve",
    "كوهيرينت_ليسينسيد_سيتوبتولس_ديست_روت": "coherent.licensed.setuptools.dist_root",
    "كوهيرينت_ليسينسيد_سيتوبتولس_وارن_يف_خطأ": "coherent.licensed.setuptools.warn_if_false",
    "كوهيرينت_ليسينسيد_سيتوبتولس_ينابليد": "coherent.licensed.setuptools.enabled",
    "كوهيرينت_ليسينسيد_سيتوبتولس_ينجيكت": "coherent.licensed.setuptools.inject",
    "كوهيرينت_ليسينسيد_ينجيكت_سنة": "coherent.licensed.inject_year",
}

COHERENT_LICENSED_CONSTS = {
}

IMPORT_MODULES = ['coherent', 'coherent.licensed', 'coherent.licensed.setuptools']
IMPORT_CHECK = r"(?<![\w.])(?:coherent)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

COHERENT_LICENSED_HELP = [
    "# coherent_licensed - مكتبة coherent للغة APL",
]

_COHERENT_LICENSED_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _coherent_licensed_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in COHERENT_LICENSED_CONSTS:
        return COHERENT_LICENSED_CONSTS[word]
    if word in COHERENT_LICENSED_FUNCS:
        return COHERENT_LICENSED_FUNCS[word] + (open_paren or "")
    return match.group(0)


def COHERENT_LICENSED_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _COHERENT_LICENSED_TOKEN.sub(_coherent_licensed_replace, text)
