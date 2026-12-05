# مكتبة census للغة APL

مكتبة census للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `census`.

## التثبيت

```
عمار مكتبة تحميل census
```

أو من داخل مشروعك:

```apl
استورد census
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `census`، فلازم تكون متسطبة:

```
pip install census
```

## الكلمات اللي بتضيفها

**62 عنصراً عربياً** (الدوال: 59، الثوابت: 3).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `سينسوس_كور_ACS_1_دب_كلينت` | `census.core.ACS1DpClient` | دالة |
| `سينسوس_كور_ACS_1_كلينت` | `census.core.ACS1Client` | دالة |
| `سينسوس_كور_ACS_1_كلينت_حالة_كاونتي_سوبديفيسيون` | `census.core.ACS1Client.state_county_subdivision` | دالة |
| `سينسوس_كور_ACS_3_دب_كلينت` | `census.core.ACS3DpClient` | دالة |
| `سينسوس_كور_ACS_3_كلينت` | `census.core.ACS3Client` | دالة |
| `سينسوس_كور_ACS_3_كلينت_حالة_كاونتي_سوبديفيسيون` | `census.core.ACS3Client.state_county_subdivision` | دالة |
| `سينسوس_كور_ACS_5_دب_كلينت` | `census.core.ACS5DpClient` | دالة |
| `سينسوس_كور_ACS_5_ست_كلينت` | `census.core.ACS5StClient` | دالة |
| `سينسوس_كور_ACS_5_كلينت` | `census.core.ACS5Client` | دالة |
| `سينسوس_كور_ACS_5_كلينت_حالة_زيبكود` | `census.core.ACS5Client.state_zipcode` | دالة |
| `سينسوس_كور_ACS_5_كلينت_حالة_كاونتي_بلوكجراوب` | `census.core.ACS5Client.state_county_blockgroup` | دالة |
| `سينسوس_كور_ACS_5_كلينت_حالة_كاونتي_تراكت` | `census.core.ACS5Client.state_county_tract` | دالة |
| `سينسوس_كور_ACS_5_كلينت_حالة_كاونتي_سوبديفيسيون` | `census.core.ACS5Client.state_county_subdivision` | دالة |
| `سينسوس_كور_ACS_5_كلينت_زيبكود` | `census.core.ACS5Client.zipcode` | دالة |
| `سينسوس_كور_ACS_كلينت` | `census.core.ACSClient` | دالة |
| `سينسوس_كور_ACS_كلينت_تابليس` | `census.core.ACSClient.tables` | دالة |
| `سينسوس_كور_ACS_كلينت_جلب` | `census.core.ACSClient.get` | دالة |
| `سينسوس_كور_API_مفتاح_خطأ` | `census.core.APIKeyError` | دالة |
| `سينسوس_كور_PL_كلينت` | `census.core.PLClient` | دالة |
| `سينسوس_كور_PL_كلينت_تابليس` | `census.core.PLClient.tables` | دالة |
| `سينسوس_كور_PL_كلينت_جلب` | `census.core.PLClient.get` | دالة |
| `سينسوس_كور_PL_كلينت_حالة_كاونتي_بلوكجراوب` | `census.core.PLClient.state_county_blockgroup` | دالة |
| `سينسوس_كور_PL_كلينت_حالة_كاونتي_تراكت` | `census.core.PLClient.state_county_tract` | دالة |
| `سينسوس_كور_PL_كلينت_حالة_كاونتي_سوبديفيسيون` | `census.core.PLClient.state_county_subdivision` | دالة |
| `سينسوس_كور_SF_1_كلينت` | `census.core.SF1Client` | دالة |
| `سينسوس_كور_SF_1_كلينت_تابليس` | `census.core.SF1Client.tables` | دالة |
| `سينسوس_كور_SF_1_كلينت_جلب` | `census.core.SF1Client.get` | دالة |
| `سينسوس_كور_SF_1_كلينت_حالة_ديستريكت_بلاك` | `census.core.SF1Client.state_district_place` | دالة |
| `سينسوس_كور_SF_1_كلينت_حالة_زيبكود` | `census.core.SF1Client.state_zipcode` | دالة |
| `سينسوس_كور_SF_1_كلينت_حالة_كاونتي_بلوكجراوب` | `census.core.SF1Client.state_county_blockgroup` | دالة |
| `سينسوس_كور_SF_1_كلينت_حالة_كاونتي_تراكت` | `census.core.SF1Client.state_county_tract` | دالة |
| `سينسوس_كور_SF_1_كلينت_حالة_كاونتي_سوبديفيسيون` | `census.core.SF1Client.state_county_subdivision` | دالة |
| `سينسوس_كور_SF_1_كلينت_حالة_كسا` | `census.core.SF1Client.state_csa` | دالة |
| `سينسوس_كور_SF_1_كلينت_حالة_مسا` | `census.core.SF1Client.state_msa` | دالة |
| `سينسوس_كور_إعادة_محاولة_عند_ترانسينت_خطأ` | `census.core.retry_on_transient_error` | دالة |
| `سينسوس_كور_تشونكس` | `census.core.chunks` | دالة |
| `سينسوس_كور_جديد_سيسيون` | `census.core.new_session` | دالة |
| `سينسوس_كور_سوبورتيد_يرس` | `census.core.supported_years` | دالة |
| `سينسوس_كور_سينسوس` | `census.core.Census` | دالة |
| `سينسوس_كور_سينسوس_استثناء` | `census.core.CensusException` | دالة |
| `سينسوس_كور_عشري_ور_نص` | `census.core.float_or_str` | دالة |
| `سينسوس_كور_قائمة_ور_نص` | `census.core.list_or_str` | دالة |
| `سينسوس_كور_كلينت` | `census.core.Client` | دالة |
| `سينسوس_كور_كلينت_تابليس` | `census.core.Client.tables` | دالة |
| `سينسوس_كور_كلينت_جلب` | `census.core.Client.get` | دالة |
| `سينسوس_كور_كلينت_حالة` | `census.core.Client.state` | دالة |
| `سينسوس_كور_كلينت_حالة_بلاك` | `census.core.Client.state_place` | دالة |
| `سينسوس_كور_كلينت_حالة_ديستريكت` | `census.core.Client.state_district` | دالة |
| `سينسوس_كور_كلينت_حالة_كاونتي` | `census.core.Client.state_county` | دالة |
| `سينسوس_كور_كلينت_حالة_كونجريسيونال_ديستريكت` | `census.core.Client.state_congressional_district` | دالة |
| `سينسوس_كور_كلينت_حالة_ليجيسلاتيف_ديستريكت_لوير` | `census.core.Client.state_legislative_district_lower` | دالة |
| `سينسوس_كور_كلينت_حالة_ليجيسلاتيف_ديستريكت_وبير` | `census.core.Client.state_legislative_district_upper` | دالة |
| `سينسوس_كور_كلينت_فيلدس` | `census.core.Client.fields` | دالة |
| `سينسوس_كور_كلينت_كومبينيد_ستاتيستيكال_اري` | `census.core.Client.combined_statistical_area` | دالة |
| `سينسوس_كور_كلينت_كويري` | `census.core.Client.query` | دالة |
| `سينسوس_كور_كلينت_مسا` | `census.core.Client.msa` | دالة |
| `سينسوس_كور_كلينت_وس` | `census.core.Client.us` | دالة |
| `سينسوس_كور_ميرج` | `census.core.merge` | دالة |
| `سينسوس_كور_ونسوبورتيد_سنة_استثناء` | `census.core.UnsupportedYearException` | دالة |
| `سينسوس_ALL` | `census.ALL` | ثابت |
| `سينسوس_كور_ALL` | `census.core.ALL` | ثابت |
| `سينسوس_كور_سينسوس_ALL` | `census.core.Census.ALL` | ثابت |
