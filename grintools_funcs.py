"""مولّد تلقائياً — مكتبة grintools لـ APL.

مكتبة grintools للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية grintools، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

GRINTOOLS_FUNCS = {
    "جرينتولس_افتراضي_موديل_مسار": "grintools.default_model_path",
    "جرينتولس_بلوت_باليت_ناميس": "grintools.plot.palette_names",
    "جرينتولس_بلوت_بلوت_انحياز": "grintools.plot.plot_bias",
    "جرينتولس_بلوت_بلوت_انحياز_جمّع": "grintools.plot.plot_bias_group",
    "جرينتولس_بلوت_بلوت_بارامس": "grintools.plot.plot_params",
    "جرينتولس_بلوت_بلوت_بارامس_جمّع": "grintools.plot.plot_params_group",
    "جرينتولس_بلوت_بلوت_بريسيسيون_جمّع": "grintools.plot.plot_precision_group",
    "جرينتولس_بلوت_بلوت_دياجنوستيكس": "grintools.plot.plot_diagnostics",
    "جرينتولس_بلوت_بلوت_سباك": "grintools.plot.plot_space",
    "جرينتولس_بلوت_بلوت_سباك_جمّع": "grintools.plot.plot_space_group",
    "جرينتولس_بلوت_بلوت_كونستروكتس": "grintools.plot.plot_constructs",
    "جرينتولس_بلوت_بلوت_موديل_كلاسيس": "grintools.plot.plot_model_classes",
    "جرينتولس_بلوت_بلوت_يمبيريكال_انحياز": "grintools.plot.plot_empirical_bias",
    "جرينتولس_بلوت_بلوت_يمبيريكال_انحياز_جمّع": "grintools.plot.plot_empirical_bias_group",
    "جرينتولس_بلوت_تيدي": "grintools.plot.tidy",
    "جرينتولس_كريتيريون_إيقاف_عند_بريسيسيون": "grintools.criterion.stop_on_precision",
    "جرينتولس_كريتيريون_تارجيت": "grintools.criterion.Target",
    "جرينتولس_كريتيريون_تارجيت_بروبابيليتي": "grintools.criterion.Target.probability",
    "جرينتولس_كريتيريون_تارجيت_بريسيسيون": "grintools.criterion.Target.precision",
    "جرينتولس_كريتيريون_تارجيت_تشيك": "grintools.criterion.Target.check",
    "جرينتولس_كريتيريون_ديسيسيون": "grintools.criterion.Decision",
    "جرينتولس_كريتيريون_ديسيسيون_سوماري": "grintools.criterion.Decision.summary",
    "جرينتولس_كريتيريون_كريتيريون": "grintools.criterion.Criterion",
    "جرينتولس_كريتيريون_كريتيريون_يفالوات": "grintools.criterion.Criterion.evaluate",
    "جرينتولس_كلي_اقرأ_ماتريكس": "grintools.cli.read_matrix",
    "جرينتولس_كلي_مين": "grintools.cli.main",
    "جرينتولس_ونكس_جرين_ونكس": "grintools.onnx.GrinOnnx",
    "جرينتولس_ونكس_فيريفي_بوندليد_موديل": "grintools.onnx.verify_bundled_model",
    "جرينتولس_ونكس_ونكس_نتيجة": "grintools.onnx.OnnxResult",
    "جرينتولس_ونكس_ونكس_نتيجة_سوماري": "grintools.onnx.OnnxResult.summary",
    "جرينتولس_ينفير": "grintools.infer",
    "جرينتولس_يو_إلى_كونفوسيون": "grintools.io.to_confusion",
    "جرينتولس_يو_ديسكريب": "grintools.io.describe",
    "جرينتولس_يو_ريسبونس_انحياز": "grintools.io.response_bias",
    "جرينتولس_يو_فيت": "grintools.io.fit",
    "جرينتولس_يو_كونفوسيون_ينبوت": "grintools.io.ConfusionInput",
    "جرينتولس_يو_يمبيريكال_انحياز": "grintools.io.empirical_bias",
}

GRINTOOLS_CONSTS = {
    "جرينتولس_بلوت_INK": "grintools.plot.INK",
    "جرينتولس_بلوت_MUTE": "grintools.plot.MUTE",
    "جرينتولس_بلوت_PAPER": "grintools.plot.PAPER",
    "جرينتولس_بلوت_افتراضي_باليت": "grintools.plot.DEFAULT_PALETTE",
}

IMPORT_MODULES = ['grintools', 'grintools.cli', 'grintools.criterion', 'grintools.io', 'grintools.onnx', 'grintools.plot']
IMPORT_CHECK = r"(?<![\w.])(?:grintools)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

GRINTOOLS_HELP = [
    "# grintools - مكتبة grintools للغة APL",
]

_GRINTOOLS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _grintools_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in GRINTOOLS_CONSTS:
        return GRINTOOLS_CONSTS[word]
    if word in GRINTOOLS_FUNCS:
        return GRINTOOLS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def GRINTOOLS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _GRINTOOLS_TOKEN.sub(_grintools_replace, text)
