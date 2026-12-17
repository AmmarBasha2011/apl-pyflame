"""مولّد تلقائياً — مكتبة pyflame لـ APL.

مكتبة pyflame للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pyflame، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYFLAME_FUNCS = {
    "بيفلام_رونير_مين": "pyflame.runner.main",
    "بيفلام_ريندير_ستاك_كاونتس_إلى_سفج": "pyflame.render.stack_counts_to_svg",
    "بيفلام_سامبلير_سامبلير": "pyflame.sampler.Sampler",
    "بيفلام_سامبلير_سامبلير_إيقاف": "pyflame.sampler.Sampler.stop",
    "بيفلام_ستاك_باك_ستاك": "pyflame.stack.pack_stack",
    "بيفلام_ستاك_ونباك_ستاك": "pyflame.stack.unpack_stack",
    "بيفلام_يبيثون_بي_فلام_ماجيك": "pyflame.ipython.PyFlameMagic",
    "بيفلام_يبيثون_بي_فلام_ماجيك_بيفلام": "pyflame.ipython.PyFlameMagic.pyflame",
    "بيفلام_يبيثون_حمّل_يبيثون_يكستينسيون": "pyflame.ipython.load_ipython_extension",
    "بيفلام_يكسيبتيونس_ميسينج_فلاميجراف_سكريبت": "pyflame.exceptions.MissingFlamegraphScript",
}

PYFLAME_CONSTS = {
    "بيفلام_يبيثون_كومبيل_فيلينام": "pyflame.ipython.COMPILE_FILENAME",
}

IMPORT_MODULES = ['pyflame', 'pyflame.exceptions', 'pyflame.ipython', 'pyflame.render', 'pyflame.runner', 'pyflame.sampler', 'pyflame.stack']
IMPORT_CHECK = r"(?<![\w.])(?:pyflame)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYFLAME_HELP = [
    "# pyflame - مكتبة pyflame للغة APL",
]

_PYFLAME_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pyflame_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYFLAME_CONSTS:
        return PYFLAME_CONSTS[word]
    if word in PYFLAME_FUNCS:
        return PYFLAME_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYFLAME_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYFLAME_TOKEN.sub(_pyflame_replace, text)
