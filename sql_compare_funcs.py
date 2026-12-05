"""مولّد تلقائياً — مكتبة sql_compare لـ APL.

مكتبة sql_compare للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية sql_compare، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SQL_COMPARE_FUNCS = {
    "سقل_كومبار_توكين": "sql_compare.Token",
    "سقل_كومبار_توكين_قائمة": "sql_compare.TokenList",
    "سقل_كومبار_جلب_ديف": "sql_compare.get_diff",
    "سقل_كومبار_ديف": "sql_compare.diff",
    "سقل_كومبار_ديف_فيليس": "sql_compare.diff_files",
    "سقل_كومبار_ستاتيمينت": "sql_compare.Statement",
    "سقل_كومبار_قسّم_يدينتيفير_نتيجة": "sql_compare.SplitIdentifierResult",
    "سقل_كومبار_كومبار": "sql_compare.compare",
    "سقل_كومبار_كومبار_فيليس": "sql_compare.compare_files",
    "سقل_كومبار_ونورديريد_توكين_قائمة": "sql_compare.UnorderedTokenList",
    "سقل_كومبار_ونورديريد_توكين_قائمة_هل_ونورديريد": "sql_compare.UnorderedTokenList.is_unordered",
}

SQL_COMPARE_CONSTS = {
    "سقل_كومبار_ستاتيمينت_ونكنون_TYPE": "sql_compare.Statement.UNKNOWN_TYPE",
}

IMPORT_MODULES = ['sql_compare']
IMPORT_CHECK = r"(?<![\w.])(?:sql_compare)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SQL_COMPARE_HELP = [
    "# sql_compare - مكتبة sql_compare للغة APL",
]

_SQL_COMPARE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _sql_compare_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SQL_COMPARE_CONSTS:
        return SQL_COMPARE_CONSTS[word]
    if word in SQL_COMPARE_FUNCS:
        return SQL_COMPARE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SQL_COMPARE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SQL_COMPARE_TOKEN.sub(_sql_compare_replace, text)
