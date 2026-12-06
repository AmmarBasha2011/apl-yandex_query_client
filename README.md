# مكتبة yandex_query_client للغة APL

مكتبة yandex_query_client للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `yandex_query_client`.

## التثبيت

```
عمار مكتبة تحميل yandex_query_client
```

أو من داخل مشروعك:

```apl
استورد yandex_query_client
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `yandex_query_client`، فلازم تكون متسطبة:

```
pip install yandex-query-client
```

## الكلمات اللي بتضيفها

**23 عنصراً عربياً** (الدوال: 20، الثوابت: 3).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `يانديكس_كويري_كلينت_كويري_ريسولتس_YQ_ريسولتس` | `yandex_query_client.query_results.YQResults` | دالة |
| `يانديكس_كويري_كلينت_كويري_ريسولتس_YQ_ريسولتس_إلى_تابل` | `yandex_query_client.query_results.YQResults.to_table` | دالة |
| `يانديكس_كويري_كلينت_كويري_ريسولتس_YQ_ريسولتس_إلى_داتافرام` | `yandex_query_client.query_results.YQResults.to_dataframe` | دالة |
| `يانديكس_كويري_كلينت_كويري_ريسولتس_YQ_ريسولتس_يد` | `yandex_query_client.query_results.YQResults.id` | دالة |
| `يانديكس_كويري_كلينت_هتب_كلينت_YQ_هتب_كلينت` | `yandex_query_client.http_client.YQHttpClient` | دالة |
| `يانديكس_كويري_كلينت_هتب_كلينت_YQ_هتب_كلينت_أغلق` | `yandex_query_client.http_client.YQHttpClient.close` | دالة |
| `يانديكس_كويري_كلينت_هتب_كلينت_YQ_هتب_كلينت_إعداد` | `yandex_query_client.http_client.YQHttpClientConfig` | دالة |
| `يانديكس_كويري_كلينت_هتب_كلينت_YQ_هتب_كلينت_إنشاء_كويري` | `yandex_query_client.http_client.YQHttpClient.create_query` | دالة |
| `يانديكس_كويري_كلينت_هتب_كلينت_YQ_هتب_كلينت_إيقاف_كويري` | `yandex_query_client.http_client.YQHttpClient.stop_query` | دالة |
| `يانديكس_كويري_كلينت_هتب_كلينت_YQ_هتب_كلينت_استثناء` | `yandex_query_client.http_client.YQHttpClientException` | دالة |
| `يانديكس_كويري_كلينت_هتب_كلينت_YQ_هتب_كلينت_انتظار_كويري_إلى_سوكسيد` | `yandex_query_client.http_client.YQHttpClient.wait_query_to_succeed` | دالة |
| `يانديكس_كويري_كلينت_هتب_كلينت_YQ_هتب_كلينت_انتظار_كويري_إلى_كومبليت` | `yandex_query_client.http_client.YQHttpClient.wait_query_to_complete` | دالة |
| `يانديكس_كويري_كلينت_هتب_كلينت_YQ_هتب_كلينت_جلب_كويري` | `yandex_query_client.http_client.YQHttpClient.get_query` | دالة |
| `يانديكس_كويري_كلينت_هتب_كلينت_YQ_هتب_كلينت_جلب_كويري_ستاتوس` | `yandex_query_client.http_client.YQHttpClient.get_query_status` | دالة |
| `يانديكس_كويري_كلينت_هتب_كلينت_YQ_هتب_كلينت_جلب_كويري_كل_نتيجة_سيتس` | `yandex_query_client.http_client.YQHttpClient.get_query_all_result_sets` | دالة |
| `يانديكس_كويري_كلينت_هتب_كلينت_YQ_هتب_كلينت_جلب_كويري_نتيجة_ضبط` | `yandex_query_client.http_client.YQHttpClient.get_query_result_set` | دالة |
| `يانديكس_كويري_كلينت_هتب_كلينت_YQ_هتب_كلينت_جلب_كويري_نتيجة_ضبط_باج` | `yandex_query_client.http_client.YQHttpClient.get_query_result_set_page` | دالة |
| `يانديكس_كويري_كلينت_هتب_كلينت_YQ_هتب_كلينت_جلب_وبينابي_سبيك` | `yandex_query_client.http_client.YQHttpClient.get_openapi_spec` | دالة |
| `يانديكس_كويري_كلينت_هتب_كلينت_YQ_هتب_كلينت_كومبوس_كويري_ويب_لينك` | `yandex_query_client.http_client.YQHttpClient.compose_query_web_link` | دالة |
| `يانديكس_كويري_كلينت_هتب_كلينت_YQ_هتب_كلينت_نتيجة_ضبط_إلى_داتافرام` | `yandex_query_client.http_client.YQHttpClient.result_set_to_dataframe` | دالة |
| `يانديكس_كويري_كلينت_هتب_كلينت_BACK_OFF_عامل` | `yandex_query_client.http_client.BACK_OFF_FACTOR` | ثابت |
| `يانديكس_كويري_كلينت_هتب_كلينت_MAX_RETRY_FOR_سيسيون` | `yandex_query_client.http_client.MAX_RETRY_FOR_SESSION` | ثابت |
| `يانديكس_كويري_كلينت_هتب_كلينت_TIME_بيتوين_ريتريس` | `yandex_query_client.http_client.TIME_BETWEEN_RETRIES` | ثابت |
