Last updated: 2026-12-06

# مكتبة aresponses للغة APL

مكتبة aresponses للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `aresponses`.

## التثبيت

```
عمار مكتبة تحميل aresponses
```

أو من داخل مشروعك:

```apl
استورد aresponses
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `aresponses`، فلازم تكون متسطبة:

```
pip install aresponses
```

## الكلمات اللي بتضيفها

**18 عنصراً عربياً** (الدوال: 17، الثوابت: 1).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `اريسبونسيس_مين_راو_ريسبونس` | `aresponses.main.RawResponse` | دالة |
| `اريسبونسيس_مين_راو_ريسبونس_اكتب_يوف` | `aresponses.main.RawResponse.write_eof` | دالة |
| `اريسبونسيس_مين_راوت` | `aresponses.main.Route` | دالة |
| `اريسبونسيس_مين_راوت_مطابقات` | `aresponses.main.Route.matches` | دالة |
| `اريسبونسيس_مين_راوتينج_سجل` | `aresponses.main.RoutingLog` | دالة |
| `اريسبونسيس_مين_ريسبونسيس_موك_سيرفير` | `aresponses.main.ResponsesMockServer` | دالة |
| `اريسبونسيس_مين_ريسبونسيس_موك_سيرفير_أضف` | `aresponses.main.ResponsesMockServer.add` | دالة |
| `اريسبونسيس_مين_ريسبونسيس_موك_سيرفير_أضف_لوكال_باسثراوغ` | `aresponses.main.ResponsesMockServer.add_local_passthrough` | دالة |
| `اريسبونسيس_مين_ريسبونسيس_موك_سيرفير_اسيرت_بلان_ستريكتلي_فولويد` | `aresponses.main.ResponsesMockServer.assert_plan_strictly_followed` | دالة |
| `اريسبونسيس_مين_ريسبونسيس_موك_سيرفير_اسيرت_كاليد_ين_وردير` | `aresponses.main.ResponsesMockServer.assert_called_in_order` | دالة |
| `اريسبونسيس_مين_ريسبونسيس_موك_سيرفير_اسيرت_كل_ريكويستس_ماتشيد` | `aresponses.main.ResponsesMockServer.assert_all_requests_matched` | دالة |
| `اريسبونسيس_مين_ريسبونسيس_موك_سيرفير_اسيرت_نو_ونوسيد_راوتيس` | `aresponses.main.ResponsesMockServer.assert_no_unused_routes` | دالة |
| `اريسبونسيس_مين_ريسبونسيس_موك_سيرفير_باسثراوغ` | `aresponses.main.ResponsesMockServer.passthrough` | دالة |
| `اريسبونسيس_يرورس_اريسبونسيس_اسيرتيون_خطأ` | `aresponses.errors.AresponsesAssertionError` | دالة |
| `اريسبونسيس_يرورس_نو_راوت_فاوند_خطأ` | `aresponses.errors.NoRouteFoundError` | دالة |
| `اريسبونسيس_يرورس_ونورديريد_راوت_استدعاء_خطأ` | `aresponses.errors.UnorderedRouteCallError` | دالة |
| `اريسبونسيس_يرورس_ونوسيد_راوت_خطأ` | `aresponses.errors.UnusedRouteError` | دالة |
| `اريسبونسيس_مين_ريسبونسيس_موك_سيرفير_ينفينيتي` | `aresponses.main.ResponsesMockServer.INFINITY` | ثابت |
