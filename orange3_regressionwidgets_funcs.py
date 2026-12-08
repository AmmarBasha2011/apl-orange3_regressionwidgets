"""مولّد تلقائياً — مكتبة orange3_regressionwidgets لـ APL.

مكتبة orangecontrib للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية orangecontrib، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ORANGE3_REGRESSIONWIDGETS_FUNCS = {
    "ورانجيكونتريب_ريجريسيونسوماري_ويدجيتس_OW_باكوارد_يليميناتيون_OW_باكوارد_يليميناتيون": "orangecontrib.regressionsummary.widgets.OWBackwardElimination.OWBackwardElimination",
    "ورانجيكونتريب_ريجريسيونسوماري_ويدجيتس_OW_باكوارد_يليميناتيون_OW_باكوارد_يليميناتيون_شغّل_يليميناتيون": "orangecontrib.regressionsummary.widgets.OWBackwardElimination.OWBackwardElimination.run_elimination",
    "ورانجيكونتريب_ريجريسيونسوماري_ويدجيتس_OW_باكوارد_يليميناتيون_OW_باكوارد_يليميناتيون_ضبط_بيانات": "orangecontrib.regressionsummary.widgets.OWBackwardElimination.OWBackwardElimination.set_data",
    "ورانجيكونتريب_ريجريسيونسوماري_ويدجيتس_OW_ريجريسيون_سوماري_OW_ريجريسيون_سوماري": "orangecontrib.regressionsummary.widgets.OWRegressionSummary.OWRegressionSummary",
    "ورانجيكونتريب_ريجريسيونسوماري_ويدجيتس_OW_ريجريسيون_سوماري_OW_ريجريسيون_سوماري_إنشاء_اوتبوت_تابل": "orangecontrib.regressionsummary.widgets.OWRegressionSummary.OWRegressionSummary.create_output_table",
    "ورانجيكونتريب_ريجريسيونسوماري_ويدجيتس_OW_ريجريسيون_سوماري_OW_ريجريسيون_سوماري_إنشاء_تسف_فور_يكسيل": "orangecontrib.regressionsummary.widgets.OWRegressionSummary.OWRegressionSummary.create_tsv_for_excel",
    "ورانجيكونتريب_ريجريسيونسوماري_ويدجيتس_OW_ريجريسيون_سوماري_OW_ريجريسيون_سوماري_جينيرات_سوماري": "orangecontrib.regressionsummary.widgets.OWRegressionSummary.OWRegressionSummary.generate_summary",
    "ورانجيكونتريب_ريجريسيونسوماري_ويدجيتس_OW_ريجريسيون_سوماري_OW_ريجريسيون_سوماري_ضبط_بيانات": "orangecontrib.regressionsummary.widgets.OWRegressionSummary.OWRegressionSummary.set_data",
}

ORANGE3_REGRESSIONWIDGETS_CONSTS = {
    "ورانجيكونتريب_ريجريسيونسوماري_ويدجيتس_ICON": "orangecontrib.regressionsummary.widgets.ICON",
    "ورانجيكونتريب_ريجريسيونسوماري_ويدجيتس_NAME": "orangecontrib.regressionsummary.widgets.NAME",
    "ورانجيكونتريب_ريجريسيونسوماري_ويدجيتس_باكجراوند": "orangecontrib.regressionsummary.widgets.BACKGROUND",
    "ورانجيكونتريب_ريجريسيونسوماري_ويدجيتس_بريوريتي": "orangecontrib.regressionsummary.widgets.PRIORITY",
    "ورانجيكونتريب_ريجريسيونسوماري_ويدجيتس_ديسكريبتيون": "orangecontrib.regressionsummary.widgets.DESCRIPTION",
}

IMPORT_MODULES = ['orangecontrib', 'orangecontrib.regressionsummary.widgets', 'orangecontrib.regressionsummary.widgets.OWBackwardElimination', 'orangecontrib.regressionsummary.widgets.OWRegressionSummary']
IMPORT_CHECK = r"(?<![\w.])(?:orangecontrib)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ORANGE3_REGRESSIONWIDGETS_HELP = [
    "# orange3_regressionwidgets - مكتبة orangecontrib للغة APL",
]

_ORANGE3_REGRESSIONWIDGETS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _orange3_regressionwidgets_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ORANGE3_REGRESSIONWIDGETS_CONSTS:
        return ORANGE3_REGRESSIONWIDGETS_CONSTS[word]
    if word in ORANGE3_REGRESSIONWIDGETS_FUNCS:
        return ORANGE3_REGRESSIONWIDGETS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ORANGE3_REGRESSIONWIDGETS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ORANGE3_REGRESSIONWIDGETS_TOKEN.sub(_orange3_regressionwidgets_replace, text)
