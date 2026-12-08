"""مولّد تلقائياً — مكتبة python_safer لـ APL.

مكتبة safer للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية safer، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYTHON_SAFER_FUNCS = {
    "سافير_ابي_ابي_استدعاء_جلب_مكمكس": "safer.api.api_call_get_mcmx",
    "سافير_ابي_ابي_استدعاء_جلب_وسدوت": "safer.api.api_call_get_usdot",
    "سافير_ابي_ابي_استدعاء_سيرتش": "safer.api.api_call_search",
    "سافير_ريسولتس_سيرتش_نتيجة": "safer.results.SearchResult",
    "سافير_ريسولتس_سيرتش_نتيجة_جلب_كومباني_سنابشوت": "safer.results.SearchResult.get_company_snapshot",
    "سافير_ريسولتس_سيرتش_نتيجة_ضبط": "safer.results.SearchResultSet",
    "سافير_ريسولتس_كومباني": "safer.results.Company",
    "سافير_ريسولتس_كومباني_إلى_جسون": "safer.results.Company.to_json",
    "سافير_ريسولتس_كومباني_إلى_قاموس": "safer.results.Company.to_dict",
    "سافير_ريسولتس_كومباني_افتح_ورل": "safer.results.Company.open_url",
    "سافير_سيرتش_كومباني_سنابشوت": "safer.search.CompanySnapshot",
    "سافير_سيرتش_كومباني_سنابشوت_جلب_حسب_مك_مكس_رقم": "safer.search.CompanySnapshot.get_by_mc_mx_number",
    "سافير_سيرتش_كومباني_سنابشوت_جلب_حسب_وسدوت_رقم": "safer.search.CompanySnapshot.get_by_usdot_number",
    "سافير_سيرتش_كومباني_سنابشوت_سيرتش": "safer.search.CompanySnapshot.search",
    "سافير_كراولير_بارس_هتمل_إلى_تري": "safer.crawler.parse_html_to_tree",
    "سافير_هتمل_بروسيس_سيرتش_نتيجة_هتمل": "safer.html.process_search_result_html",
    "سافير_هتمل_بروسيس_فينال_ديكتيوناري": "safer.html.process_final_dictionary",
    "سافير_هتمل_بروسيس_كومباني_سنابشوت": "safer.html.process_company_snapshot",
    "سافير_هتمل_بروسيس_يكستراكتيد_نص": "safer.html.process_extracted_text",
    "سافير_هتمل_جلب_أول_عنصر_ور_لاشيء": "safer.html.get_first_item_or_none",
    "سافير_هتمل_ديبوج_برينت_يليمينت": "safer.html.debug_print_element",
    "سافير_يكسيبتيونس_SAFER_ونريتشابل_استثناء": "safer.exceptions.SAFERUnreachableException",
    "سافير_يكسيبتيونس_كومباني_سنابشوت_نوت_فاوند_استثناء": "safer.exceptions.CompanySnapshotNotFoundException",
}

PYTHON_SAFER_CONSTS = {
    "سافير_ابي_SAFER_QUERY_URL": "safer.api.SAFER_QUERY_URL",
    "سافير_ابي_SAFER_كيورد_URL": "safer.api.SAFER_KEYWORD_URL",
}

IMPORT_MODULES = ['safer', 'safer.api', 'safer.crawler', 'safer.exceptions', 'safer.html', 'safer.results', 'safer.search']
IMPORT_CHECK = r"(?<![\w.])(?:safer)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYTHON_SAFER_HELP = [
    "# python_safer - مكتبة safer للغة APL",
]

_PYTHON_SAFER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _python_safer_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYTHON_SAFER_CONSTS:
        return PYTHON_SAFER_CONSTS[word]
    if word in PYTHON_SAFER_FUNCS:
        return PYTHON_SAFER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYTHON_SAFER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYTHON_SAFER_TOKEN.sub(_python_safer_replace, text)
