Last updated: 2026-12-08

# مكتبة python_safer للغة APL

مكتبة safer للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `safer`.

## التثبيت

```
عمار مكتبة تحميل python_safer
```

أو من داخل مشروعك:

```apl
استورد safer
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `safer`، فلازم تكون متسطبة:

```
pip install python-safer
```

## الكلمات اللي بتضيفها

**25 عنصراً عربياً** (الدوال: 23، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `سافير_ابي_ابي_استدعاء_جلب_مكمكس` | `safer.api.api_call_get_mcmx` | دالة |
| `سافير_ابي_ابي_استدعاء_جلب_وسدوت` | `safer.api.api_call_get_usdot` | دالة |
| `سافير_ابي_ابي_استدعاء_سيرتش` | `safer.api.api_call_search` | دالة |
| `سافير_ريسولتس_سيرتش_نتيجة` | `safer.results.SearchResult` | دالة |
| `سافير_ريسولتس_سيرتش_نتيجة_جلب_كومباني_سنابشوت` | `safer.results.SearchResult.get_company_snapshot` | دالة |
| `سافير_ريسولتس_سيرتش_نتيجة_ضبط` | `safer.results.SearchResultSet` | دالة |
| `سافير_ريسولتس_كومباني` | `safer.results.Company` | دالة |
| `سافير_ريسولتس_كومباني_إلى_جسون` | `safer.results.Company.to_json` | دالة |
| `سافير_ريسولتس_كومباني_إلى_قاموس` | `safer.results.Company.to_dict` | دالة |
| `سافير_ريسولتس_كومباني_افتح_ورل` | `safer.results.Company.open_url` | دالة |
| `سافير_سيرتش_كومباني_سنابشوت` | `safer.search.CompanySnapshot` | دالة |
| `سافير_سيرتش_كومباني_سنابشوت_جلب_حسب_مك_مكس_رقم` | `safer.search.CompanySnapshot.get_by_mc_mx_number` | دالة |
| `سافير_سيرتش_كومباني_سنابشوت_جلب_حسب_وسدوت_رقم` | `safer.search.CompanySnapshot.get_by_usdot_number` | دالة |
| `سافير_سيرتش_كومباني_سنابشوت_سيرتش` | `safer.search.CompanySnapshot.search` | دالة |
| `سافير_كراولير_بارس_هتمل_إلى_تري` | `safer.crawler.parse_html_to_tree` | دالة |
| `سافير_هتمل_بروسيس_سيرتش_نتيجة_هتمل` | `safer.html.process_search_result_html` | دالة |
| `سافير_هتمل_بروسيس_فينال_ديكتيوناري` | `safer.html.process_final_dictionary` | دالة |
| `سافير_هتمل_بروسيس_كومباني_سنابشوت` | `safer.html.process_company_snapshot` | دالة |
| `سافير_هتمل_بروسيس_يكستراكتيد_نص` | `safer.html.process_extracted_text` | دالة |
| `سافير_هتمل_جلب_أول_عنصر_ور_لاشيء` | `safer.html.get_first_item_or_none` | دالة |
| `سافير_هتمل_ديبوج_برينت_يليمينت` | `safer.html.debug_print_element` | دالة |
| `سافير_يكسيبتيونس_SAFER_ونريتشابل_استثناء` | `safer.exceptions.SAFERUnreachableException` | دالة |
| `سافير_يكسيبتيونس_كومباني_سنابشوت_نوت_فاوند_استثناء` | `safer.exceptions.CompanySnapshotNotFoundException` | دالة |
| `سافير_ابي_SAFER_QUERY_URL` | `safer.api.SAFER_QUERY_URL` | ثابت |
| `سافير_ابي_SAFER_كيورد_URL` | `safer.api.SAFER_KEYWORD_URL` | ثابت |
