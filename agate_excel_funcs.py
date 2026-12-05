"""مولّد تلقائياً — مكتبة agate_excel لـ APL.

مكتبة agateexcel للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية agateexcel، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

AGATE_EXCEL_FUNCS = {
    "اجاتيكسيل_تابل_كسلس_ديتيرمين_اجات_نوع": "agateexcel.table_xls.determine_agate_type",
    "اجاتيكسيل_تابل_كسلس_ديتيرمين_يكسيل_نوع": "agateexcel.table_xls.determine_excel_type",
    "اجاتيكسيل_تابل_كسلس_فروم_كسلس": "agateexcel.table_xls.from_xls",
    "اجاتيكسيل_تابل_كسلس_نورماليز_بولينس": "agateexcel.table_xls.normalize_booleans",
    "اجاتيكسيل_تابل_كسلس_نورماليز_داتيس": "agateexcel.table_xls.normalize_dates",
    "اجاتيكسيل_تابل_كسلسكس_فروم_كسلسكس": "agateexcel.table_xlsx.from_xlsx",
    "اجاتيكسيل_تابل_كسلسكس_نورماليز_تاريخ_ووقت": "agateexcel.table_xlsx.normalize_datetime",
    "اجاتيكسيل_تابل_كسلسكس_يملك_تاريخ_يليمينتس": "agateexcel.table_xlsx.has_date_elements",
}

AGATE_EXCEL_CONSTS = {
}

IMPORT_MODULES = ['agateexcel', 'agateexcel.table_xls', 'agateexcel.table_xlsx']
IMPORT_CHECK = r"(?<![\w.])(?:agateexcel)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

AGATE_EXCEL_HELP = [
    "# agate_excel - مكتبة agateexcel للغة APL",
]

_AGATE_EXCEL_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _agate_excel_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in AGATE_EXCEL_CONSTS:
        return AGATE_EXCEL_CONSTS[word]
    if word in AGATE_EXCEL_FUNCS:
        return AGATE_EXCEL_FUNCS[word] + (open_paren or "")
    return match.group(0)


def AGATE_EXCEL_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _AGATE_EXCEL_TOKEN.sub(_agate_excel_replace, text)
