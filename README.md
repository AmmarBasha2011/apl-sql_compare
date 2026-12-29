Last updated: 2026-12-05

# مكتبة sql_compare للغة APL

مكتبة sql_compare للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `sql_compare`.

## التثبيت

```
عمار مكتبة تحميل sql_compare
```

أو من داخل مشروعك:

```apl
استورد sql_compare
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `sql_compare`، فلازم تكون متسطبة:

```
pip install sql-compare
```

## الكلمات اللي بتضيفها

**12 عنصراً عربياً** (الدوال: 11، الثوابت: 1).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `سقل_كومبار_توكين` | `sql_compare.Token` | دالة |
| `سقل_كومبار_توكين_قائمة` | `sql_compare.TokenList` | دالة |
| `سقل_كومبار_جلب_ديف` | `sql_compare.get_diff` | دالة |
| `سقل_كومبار_ديف` | `sql_compare.diff` | دالة |
| `سقل_كومبار_ديف_فيليس` | `sql_compare.diff_files` | دالة |
| `سقل_كومبار_ستاتيمينت` | `sql_compare.Statement` | دالة |
| `سقل_كومبار_قسّم_يدينتيفير_نتيجة` | `sql_compare.SplitIdentifierResult` | دالة |
| `سقل_كومبار_كومبار` | `sql_compare.compare` | دالة |
| `سقل_كومبار_كومبار_فيليس` | `sql_compare.compare_files` | دالة |
| `سقل_كومبار_ونورديريد_توكين_قائمة` | `sql_compare.UnorderedTokenList` | دالة |
| `سقل_كومبار_ونورديريد_توكين_قائمة_هل_ونورديريد` | `sql_compare.UnorderedTokenList.is_unordered` | دالة |
| `سقل_كومبار_ستاتيمينت_ونكنون_TYPE` | `sql_compare.Statement.UNKNOWN_TYPE` | ثابت |
