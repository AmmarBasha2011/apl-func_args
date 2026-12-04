"""مولّد تلقائياً — مكتبة func_args لـ APL.

مكتبة func_args للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية func_args، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FUNC_ARGS_FUNCS = {
    "فونك_ارجس_ارج_احذف_وبتيونال": "func_args.arg.remove_optional",
    "فونك_ارجس_ارج_بريبار_كوارجس": "func_args.arg.prepare_kwargs",
    "فونك_ارجس_ارج_تشيك_ريكويريد": "func_args.arg.check_required",
    "فونك_ارجس_داتاكلاس_أساس_فروزين_موديل": "func_args.dataclass.BaseFrozenModel",
    "فونك_ارجس_داتاكلاس_أساس_موديل": "func_args.dataclass.BaseModel",
    "فونك_ارجس_داتاكلاس_أساس_موديل_ميكسين": "func_args.dataclass.BaseModelMixin",
    "فونك_ارجس_داتاكلاس_أساس_موديل_ميكسين_إلى_قاموس": "func_args.dataclass.BaseModelMixin.to_dict",
    "فونك_ارجس_داتاكلاس_أساس_موديل_ميكسين_إلى_كوارجس": "func_args.dataclass.BaseModelMixin.to_kwargs",
    "فونك_ارجس_فيندور_بيتيست_كوف_هيلبير_تيمب_كود": "func_args.vendor.pytest_cov_helper.temp_cwd",
    "فونك_ارجس_فيندور_بيتيست_كوف_هيلبير_شغّل_كوف_تيست": "func_args.vendor.pytest_cov_helper.run_cov_test",
    "فونك_ارجس_فيندور_بيتيست_كوف_هيلبير_شغّل_ونيت_تيست": "func_args.vendor.pytest_cov_helper.run_unit_test",
    "فونك_ارجس_فيندور_سينتينيل_إنشاء": "func_args.vendor.sentinel.create",
    "فونك_ارجس_يكسك_بارام_خطأ": "func_args.exc.ParamError",
}

FUNC_ARGS_CONSTS = {
    "فونك_ارجس_باثس_باكاج_NAME": "func_args.paths.PACKAGE_NAME",
}

IMPORT_MODULES = ['func_args', 'func_args.arg', 'func_args.dataclass', 'func_args.exc', 'func_args.paths', 'func_args.vendor.pytest_cov_helper', 'func_args.vendor.sentinel']
IMPORT_CHECK = r"(?<![\w.])(?:func_args)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FUNC_ARGS_HELP = [
    "# func_args - مكتبة func_args للغة APL",
]

_FUNC_ARGS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _func_args_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FUNC_ARGS_CONSTS:
        return FUNC_ARGS_CONSTS[word]
    if word in FUNC_ARGS_FUNCS:
        return FUNC_ARGS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FUNC_ARGS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FUNC_ARGS_TOKEN.sub(_func_args_replace, text)
