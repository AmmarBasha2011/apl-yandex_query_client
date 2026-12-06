"""مولّد تلقائياً — مكتبة yandex_query_client لـ APL.

مكتبة yandex_query_client للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية yandex_query_client، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

YANDEX_QUERY_CLIENT_FUNCS = {
    "يانديكس_كويري_كلينت_كويري_ريسولتس_YQ_ريسولتس": "yandex_query_client.query_results.YQResults",
    "يانديكس_كويري_كلينت_كويري_ريسولتس_YQ_ريسولتس_إلى_تابل": "yandex_query_client.query_results.YQResults.to_table",
    "يانديكس_كويري_كلينت_كويري_ريسولتس_YQ_ريسولتس_إلى_داتافرام": "yandex_query_client.query_results.YQResults.to_dataframe",
    "يانديكس_كويري_كلينت_كويري_ريسولتس_YQ_ريسولتس_يد": "yandex_query_client.query_results.YQResults.id",
    "يانديكس_كويري_كلينت_هتب_كلينت_YQ_هتب_كلينت": "yandex_query_client.http_client.YQHttpClient",
    "يانديكس_كويري_كلينت_هتب_كلينت_YQ_هتب_كلينت_أغلق": "yandex_query_client.http_client.YQHttpClient.close",
    "يانديكس_كويري_كلينت_هتب_كلينت_YQ_هتب_كلينت_إعداد": "yandex_query_client.http_client.YQHttpClientConfig",
    "يانديكس_كويري_كلينت_هتب_كلينت_YQ_هتب_كلينت_إنشاء_كويري": "yandex_query_client.http_client.YQHttpClient.create_query",
    "يانديكس_كويري_كلينت_هتب_كلينت_YQ_هتب_كلينت_إيقاف_كويري": "yandex_query_client.http_client.YQHttpClient.stop_query",
    "يانديكس_كويري_كلينت_هتب_كلينت_YQ_هتب_كلينت_استثناء": "yandex_query_client.http_client.YQHttpClientException",
    "يانديكس_كويري_كلينت_هتب_كلينت_YQ_هتب_كلينت_انتظار_كويري_إلى_سوكسيد": "yandex_query_client.http_client.YQHttpClient.wait_query_to_succeed",
    "يانديكس_كويري_كلينت_هتب_كلينت_YQ_هتب_كلينت_انتظار_كويري_إلى_كومبليت": "yandex_query_client.http_client.YQHttpClient.wait_query_to_complete",
    "يانديكس_كويري_كلينت_هتب_كلينت_YQ_هتب_كلينت_جلب_كويري": "yandex_query_client.http_client.YQHttpClient.get_query",
    "يانديكس_كويري_كلينت_هتب_كلينت_YQ_هتب_كلينت_جلب_كويري_ستاتوس": "yandex_query_client.http_client.YQHttpClient.get_query_status",
    "يانديكس_كويري_كلينت_هتب_كلينت_YQ_هتب_كلينت_جلب_كويري_كل_نتيجة_سيتس": "yandex_query_client.http_client.YQHttpClient.get_query_all_result_sets",
    "يانديكس_كويري_كلينت_هتب_كلينت_YQ_هتب_كلينت_جلب_كويري_نتيجة_ضبط": "yandex_query_client.http_client.YQHttpClient.get_query_result_set",
    "يانديكس_كويري_كلينت_هتب_كلينت_YQ_هتب_كلينت_جلب_كويري_نتيجة_ضبط_باج": "yandex_query_client.http_client.YQHttpClient.get_query_result_set_page",
    "يانديكس_كويري_كلينت_هتب_كلينت_YQ_هتب_كلينت_جلب_وبينابي_سبيك": "yandex_query_client.http_client.YQHttpClient.get_openapi_spec",
    "يانديكس_كويري_كلينت_هتب_كلينت_YQ_هتب_كلينت_كومبوس_كويري_ويب_لينك": "yandex_query_client.http_client.YQHttpClient.compose_query_web_link",
    "يانديكس_كويري_كلينت_هتب_كلينت_YQ_هتب_كلينت_نتيجة_ضبط_إلى_داتافرام": "yandex_query_client.http_client.YQHttpClient.result_set_to_dataframe",
}

YANDEX_QUERY_CLIENT_CONSTS = {
    "يانديكس_كويري_كلينت_هتب_كلينت_BACK_OFF_عامل": "yandex_query_client.http_client.BACK_OFF_FACTOR",
    "يانديكس_كويري_كلينت_هتب_كلينت_MAX_RETRY_FOR_سيسيون": "yandex_query_client.http_client.MAX_RETRY_FOR_SESSION",
    "يانديكس_كويري_كلينت_هتب_كلينت_TIME_بيتوين_ريتريس": "yandex_query_client.http_client.TIME_BETWEEN_RETRIES",
}

IMPORT_MODULES = ['yandex_query_client', 'yandex_query_client.http_client', 'yandex_query_client.query_results']
IMPORT_CHECK = r"(?<![\w.])(?:yandex_query_client)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

YANDEX_QUERY_CLIENT_HELP = [
    "# yandex_query_client - مكتبة yandex_query_client للغة APL",
]

_YANDEX_QUERY_CLIENT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _yandex_query_client_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in YANDEX_QUERY_CLIENT_CONSTS:
        return YANDEX_QUERY_CLIENT_CONSTS[word]
    if word in YANDEX_QUERY_CLIENT_FUNCS:
        return YANDEX_QUERY_CLIENT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def YANDEX_QUERY_CLIENT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _YANDEX_QUERY_CLIENT_TOKEN.sub(_yandex_query_client_replace, text)
