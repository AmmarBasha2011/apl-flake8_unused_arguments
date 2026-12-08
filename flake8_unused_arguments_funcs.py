"""مولّد تلقائياً — مكتبة flake8_unused_arguments لـ APL.

مكتبة flake8_unused_arguments للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية flake8_unused_arguments، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FLAKE8_UNUSED_ARGUMENTS_FUNCS = {
    "فلاك_8_ونوسيد_ارجومينتس_بلوجين": "flake8_unused_arguments.Plugin",
    "فلاك_8_ونوسيد_ارجومينتس_بلوجين_أضف_خيارات": "flake8_unused_arguments.Plugin.add_options",
    "فلاك_8_ونوسيد_ارجومينتس_بلوجين_بارس_خيارات": "flake8_unused_arguments.Plugin.parse_options",
    "فلاك_8_ونوسيد_ارجومينتس_بلوجين_شغّل": "flake8_unused_arguments.Plugin.run",
    "فلاك_8_ونوسيد_ارجومينتس_جلب_ارجومينتس": "flake8_unused_arguments.get_arguments",
    "فلاك_8_ونوسيد_ارجومينتس_جلب_مزخرف_ناميس": "flake8_unused_arguments.get_decorator_names",
    "فلاك_8_ونوسيد_ارجومينتس_جلب_ونوسيد_ارجومينتس": "flake8_unused_arguments.get_unused_arguments",
    "فلاك_8_ونوسيد_ارجومينتس_فونكتيون_فيندير": "flake8_unused_arguments.FunctionFinder",
    "فلاك_8_ونوسيد_ارجومينتس_فونكتيون_فيندير_فيسيت_اسينك_فونكتيون_ديف": "flake8_unused_arguments.FunctionFinder.visit_AsyncFunctionDef",
    "فلاك_8_ونوسيد_ارجومينتس_فونكتيون_فيندير_فيسيت_فونكتيون_أنواع": "flake8_unused_arguments.FunctionFinder.visit_function_types",
    "فلاك_8_ونوسيد_ارجومينتس_فونكتيون_فيندير_فيسيت_فونكتيون_ديف": "flake8_unused_arguments.FunctionFinder.visit_FunctionDef",
    "فلاك_8_ونوسيد_ارجومينتس_فونكتيون_فيندير_فيسيت_لامبدا": "flake8_unused_arguments.FunctionFinder.visit_Lambda",
    "فلاك_8_ونوسيد_ارجومينتس_هل_دوندير_ميثود": "flake8_unused_arguments.is_dunder_method",
    "فلاك_8_ونوسيد_ارجومينتس_هل_ستوب_فونكتيون": "flake8_unused_arguments.is_stub_function",
}

FLAKE8_UNUSED_ARGUMENTS_CONSTS = {
}

IMPORT_MODULES = ['flake8_unused_arguments']
IMPORT_CHECK = r"(?<![\w.])(?:flake8_unused_arguments)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FLAKE8_UNUSED_ARGUMENTS_HELP = [
    "# flake8_unused_arguments - مكتبة flake8_unused_arguments للغة APL",
]

_FLAKE8_UNUSED_ARGUMENTS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _flake8_unused_arguments_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FLAKE8_UNUSED_ARGUMENTS_CONSTS:
        return FLAKE8_UNUSED_ARGUMENTS_CONSTS[word]
    if word in FLAKE8_UNUSED_ARGUMENTS_FUNCS:
        return FLAKE8_UNUSED_ARGUMENTS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FLAKE8_UNUSED_ARGUMENTS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FLAKE8_UNUSED_ARGUMENTS_TOKEN.sub(_flake8_unused_arguments_replace, text)
