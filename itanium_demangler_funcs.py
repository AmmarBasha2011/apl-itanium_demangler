"""مولّد تلقائياً — مكتبة itanium_demangler لـ APL.

مكتبة itanium_demangler للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية itanium_demangler، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ITANIUM_DEMANGLER_FUNCS = {
    "يتانيوم_ديمانجلير_اري_نود": "itanium_demangler.ArrayNode",
    "يتانيوم_ديمانجلير_اري_نود_طبّق": "itanium_demangler.ArrayNode.map",
    "يتانيوم_ديمانجلير_اري_نود_يسار": "itanium_demangler.ArrayNode.left",
    "يتانيوم_ديمانجلير_اري_نود_يمين": "itanium_demangler.ArrayNode.right",
    "يتانيوم_ديمانجلير_بارس": "itanium_demangler.parse",
    "يتانيوم_ديمانجلير_فونك_نود": "itanium_demangler.FuncNode",
    "يتانيوم_ديمانجلير_فونك_نود_طبّق": "itanium_demangler.FuncNode.map",
    "يتانيوم_ديمانجلير_فونك_نود_يسار": "itanium_demangler.FuncNode.left",
    "يتانيوم_ديمانجلير_فونك_نود_يمين": "itanium_demangler.FuncNode.right",
    "يتانيوم_ديمانجلير_كاست_نود": "itanium_demangler.CastNode",
    "يتانيوم_ديمانجلير_كاست_نود_طبّق": "itanium_demangler.CastNode.map",
    "يتانيوم_ديمانجلير_كاست_نود_يسار": "itanium_demangler.CastNode.left",
    "يتانيوم_ديمانجلير_كاست_نود_يمين": "itanium_demangler.CastNode.right",
    "يتانيوم_ديمانجلير_كوال_نود": "itanium_demangler.QualNode",
    "يتانيوم_ديمانجلير_كوال_نود_طبّق": "itanium_demangler.QualNode.map",
    "يتانيوم_ديمانجلير_كوال_نود_يسار": "itanium_demangler.QualNode.left",
    "يتانيوم_ديمانجلير_كوال_نود_يمين": "itanium_demangler.QualNode.right",
    "يتانيوم_ديمانجلير_ميمبير_نود": "itanium_demangler.MemberNode",
    "يتانيوم_ديمانجلير_ميمبير_نود_طبّق": "itanium_demangler.MemberNode.map",
    "يتانيوم_ديمانجلير_ميمبير_نود_يسار": "itanium_demangler.MemberNode.left",
    "يتانيوم_ديمانجلير_ميمبير_نود_يمين": "itanium_demangler.MemberNode.right",
    "يتانيوم_ديمانجلير_نود": "itanium_demangler.Node",
    "يتانيوم_ديمانجلير_نود_طبّق": "itanium_demangler.Node.map",
    "يتانيوم_ديمانجلير_نود_يسار": "itanium_demangler.Node.left",
    "يتانيوم_ديمانجلير_نود_يمين": "itanium_demangler.Node.right",
    "يتانيوم_ديمانجلير_هل_كتور_ور_دتور": "itanium_demangler.is_ctor_or_dtor",
}

ITANIUM_DEMANGLER_CONSTS = {
}

IMPORT_MODULES = ['itanium_demangler']
IMPORT_CHECK = r"(?<![\w.])(?:itanium_demangler)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ITANIUM_DEMANGLER_HELP = [
    "# itanium_demangler - مكتبة itanium_demangler للغة APL",
]

_ITANIUM_DEMANGLER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _itanium_demangler_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ITANIUM_DEMANGLER_CONSTS:
        return ITANIUM_DEMANGLER_CONSTS[word]
    if word in ITANIUM_DEMANGLER_FUNCS:
        return ITANIUM_DEMANGLER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ITANIUM_DEMANGLER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ITANIUM_DEMANGLER_TOKEN.sub(_itanium_demangler_replace, text)
