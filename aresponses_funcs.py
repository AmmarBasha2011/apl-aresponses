"""مولّد تلقائياً — مكتبة aresponses لـ APL.

مكتبة aresponses للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية aresponses، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ARESPONSES_FUNCS = {
    "اريسبونسيس_مين_راو_ريسبونس": "aresponses.main.RawResponse",
    "اريسبونسيس_مين_راو_ريسبونس_اكتب_يوف": "aresponses.main.RawResponse.write_eof",
    "اريسبونسيس_مين_راوت": "aresponses.main.Route",
    "اريسبونسيس_مين_راوت_مطابقات": "aresponses.main.Route.matches",
    "اريسبونسيس_مين_راوتينج_سجل": "aresponses.main.RoutingLog",
    "اريسبونسيس_مين_ريسبونسيس_موك_سيرفير": "aresponses.main.ResponsesMockServer",
    "اريسبونسيس_مين_ريسبونسيس_موك_سيرفير_أضف": "aresponses.main.ResponsesMockServer.add",
    "اريسبونسيس_مين_ريسبونسيس_موك_سيرفير_أضف_لوكال_باسثراوغ": "aresponses.main.ResponsesMockServer.add_local_passthrough",
    "اريسبونسيس_مين_ريسبونسيس_موك_سيرفير_اسيرت_بلان_ستريكتلي_فولويد": "aresponses.main.ResponsesMockServer.assert_plan_strictly_followed",
    "اريسبونسيس_مين_ريسبونسيس_موك_سيرفير_اسيرت_كاليد_ين_وردير": "aresponses.main.ResponsesMockServer.assert_called_in_order",
    "اريسبونسيس_مين_ريسبونسيس_موك_سيرفير_اسيرت_كل_ريكويستس_ماتشيد": "aresponses.main.ResponsesMockServer.assert_all_requests_matched",
    "اريسبونسيس_مين_ريسبونسيس_موك_سيرفير_اسيرت_نو_ونوسيد_راوتيس": "aresponses.main.ResponsesMockServer.assert_no_unused_routes",
    "اريسبونسيس_مين_ريسبونسيس_موك_سيرفير_باسثراوغ": "aresponses.main.ResponsesMockServer.passthrough",
    "اريسبونسيس_يرورس_اريسبونسيس_اسيرتيون_خطأ": "aresponses.errors.AresponsesAssertionError",
    "اريسبونسيس_يرورس_نو_راوت_فاوند_خطأ": "aresponses.errors.NoRouteFoundError",
    "اريسبونسيس_يرورس_ونورديريد_راوت_استدعاء_خطأ": "aresponses.errors.UnorderedRouteCallError",
    "اريسبونسيس_يرورس_ونوسيد_راوت_خطأ": "aresponses.errors.UnusedRouteError",
}

ARESPONSES_CONSTS = {
    "اريسبونسيس_مين_ريسبونسيس_موك_سيرفير_ينفينيتي": "aresponses.main.ResponsesMockServer.INFINITY",
}

IMPORT_MODULES = ['aresponses', 'aresponses.errors', 'aresponses.main']
IMPORT_CHECK = r"(?<![\w.])(?:aresponses)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ARESPONSES_HELP = [
    "# aresponses - مكتبة aresponses للغة APL",
]

_ARESPONSES_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _aresponses_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ARESPONSES_CONSTS:
        return ARESPONSES_CONSTS[word]
    if word in ARESPONSES_FUNCS:
        return ARESPONSES_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ARESPONSES_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ARESPONSES_TOKEN.sub(_aresponses_replace, text)
