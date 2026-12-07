"""مولّد تلقائياً — مكتبة plugincode لـ APL.

مكتبة plugincode للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية plugincode، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PLUGINCODE_FUNCS = {
    "بلوجينكود_أساس_بلوجين": "plugincode.BasePlugin",
    "بلوجينكود_أساس_بلوجين_سيتوب": "plugincode.BasePlugin.setup",
    "بلوجينكود_أساس_بلوجين_قنام": "plugincode.BasePlugin.qname",
    "بلوجينكود_أساس_بلوجين_هل_ينابليد": "plugincode.BasePlugin.is_enabled",
    "بلوجينكود_بلوجين_ماناجير": "plugincode.PluginManager",
    "بلوجينكود_بلوجين_ماناجير_حمّل_بلوجينس": "plugincode.PluginManager.load_plugins",
    "بلوجينكود_بلوجين_ماناجير_سيتوب": "plugincode.PluginManager.setup",
    "بلوجينكود_بلوجينكود_خطأ": "plugincode.PlugincodeError",
    "بلوجينكود_كوديباس_بلوجين": "plugincode.CodebasePlugin",
    "بلوجينكود_كوديباس_بلوجين_بروسيس_كوديباس": "plugincode.CodebasePlugin.process_codebase",
    "بلوجينكود_لوجير_ديبوج": "plugincode.logger_debug",
}

PLUGINCODE_CONSTS = {
    "بلوجينكود_TRACE": "plugincode.TRACE",
}

IMPORT_MODULES = ['plugincode']
IMPORT_CHECK = r"(?<![\w.])(?:plugincode)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PLUGINCODE_HELP = [
    "# plugincode - مكتبة plugincode للغة APL",
]

_PLUGINCODE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _plugincode_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PLUGINCODE_CONSTS:
        return PLUGINCODE_CONSTS[word]
    if word in PLUGINCODE_FUNCS:
        return PLUGINCODE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PLUGINCODE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PLUGINCODE_TOKEN.sub(_plugincode_replace, text)
