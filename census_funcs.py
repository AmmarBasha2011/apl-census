"""مولّد تلقائياً — مكتبة census لـ APL.

مكتبة census للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية census، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CENSUS_FUNCS = {
    "سينسوس_كور_ACS_1_دب_كلينت": "census.core.ACS1DpClient",
    "سينسوس_كور_ACS_1_كلينت": "census.core.ACS1Client",
    "سينسوس_كور_ACS_1_كلينت_حالة_كاونتي_سوبديفيسيون": "census.core.ACS1Client.state_county_subdivision",
    "سينسوس_كور_ACS_3_دب_كلينت": "census.core.ACS3DpClient",
    "سينسوس_كور_ACS_3_كلينت": "census.core.ACS3Client",
    "سينسوس_كور_ACS_3_كلينت_حالة_كاونتي_سوبديفيسيون": "census.core.ACS3Client.state_county_subdivision",
    "سينسوس_كور_ACS_5_دب_كلينت": "census.core.ACS5DpClient",
    "سينسوس_كور_ACS_5_ست_كلينت": "census.core.ACS5StClient",
    "سينسوس_كور_ACS_5_كلينت": "census.core.ACS5Client",
    "سينسوس_كور_ACS_5_كلينت_حالة_زيبكود": "census.core.ACS5Client.state_zipcode",
    "سينسوس_كور_ACS_5_كلينت_حالة_كاونتي_بلوكجراوب": "census.core.ACS5Client.state_county_blockgroup",
    "سينسوس_كور_ACS_5_كلينت_حالة_كاونتي_تراكت": "census.core.ACS5Client.state_county_tract",
    "سينسوس_كور_ACS_5_كلينت_حالة_كاونتي_سوبديفيسيون": "census.core.ACS5Client.state_county_subdivision",
    "سينسوس_كور_ACS_5_كلينت_زيبكود": "census.core.ACS5Client.zipcode",
    "سينسوس_كور_ACS_كلينت": "census.core.ACSClient",
    "سينسوس_كور_ACS_كلينت_تابليس": "census.core.ACSClient.tables",
    "سينسوس_كور_ACS_كلينت_جلب": "census.core.ACSClient.get",
    "سينسوس_كور_API_مفتاح_خطأ": "census.core.APIKeyError",
    "سينسوس_كور_PL_كلينت": "census.core.PLClient",
    "سينسوس_كور_PL_كلينت_تابليس": "census.core.PLClient.tables",
    "سينسوس_كور_PL_كلينت_جلب": "census.core.PLClient.get",
    "سينسوس_كور_PL_كلينت_حالة_كاونتي_بلوكجراوب": "census.core.PLClient.state_county_blockgroup",
    "سينسوس_كور_PL_كلينت_حالة_كاونتي_تراكت": "census.core.PLClient.state_county_tract",
    "سينسوس_كور_PL_كلينت_حالة_كاونتي_سوبديفيسيون": "census.core.PLClient.state_county_subdivision",
    "سينسوس_كور_SF_1_كلينت": "census.core.SF1Client",
    "سينسوس_كور_SF_1_كلينت_تابليس": "census.core.SF1Client.tables",
    "سينسوس_كور_SF_1_كلينت_جلب": "census.core.SF1Client.get",
    "سينسوس_كور_SF_1_كلينت_حالة_ديستريكت_بلاك": "census.core.SF1Client.state_district_place",
    "سينسوس_كور_SF_1_كلينت_حالة_زيبكود": "census.core.SF1Client.state_zipcode",
    "سينسوس_كور_SF_1_كلينت_حالة_كاونتي_بلوكجراوب": "census.core.SF1Client.state_county_blockgroup",
    "سينسوس_كور_SF_1_كلينت_حالة_كاونتي_تراكت": "census.core.SF1Client.state_county_tract",
    "سينسوس_كور_SF_1_كلينت_حالة_كاونتي_سوبديفيسيون": "census.core.SF1Client.state_county_subdivision",
    "سينسوس_كور_SF_1_كلينت_حالة_كسا": "census.core.SF1Client.state_csa",
    "سينسوس_كور_SF_1_كلينت_حالة_مسا": "census.core.SF1Client.state_msa",
    "سينسوس_كور_إعادة_محاولة_عند_ترانسينت_خطأ": "census.core.retry_on_transient_error",
    "سينسوس_كور_تشونكس": "census.core.chunks",
    "سينسوس_كور_جديد_سيسيون": "census.core.new_session",
    "سينسوس_كور_سوبورتيد_يرس": "census.core.supported_years",
    "سينسوس_كور_سينسوس": "census.core.Census",
    "سينسوس_كور_سينسوس_استثناء": "census.core.CensusException",
    "سينسوس_كور_عشري_ور_نص": "census.core.float_or_str",
    "سينسوس_كور_قائمة_ور_نص": "census.core.list_or_str",
    "سينسوس_كور_كلينت": "census.core.Client",
    "سينسوس_كور_كلينت_تابليس": "census.core.Client.tables",
    "سينسوس_كور_كلينت_جلب": "census.core.Client.get",
    "سينسوس_كور_كلينت_حالة": "census.core.Client.state",
    "سينسوس_كور_كلينت_حالة_بلاك": "census.core.Client.state_place",
    "سينسوس_كور_كلينت_حالة_ديستريكت": "census.core.Client.state_district",
    "سينسوس_كور_كلينت_حالة_كاونتي": "census.core.Client.state_county",
    "سينسوس_كور_كلينت_حالة_كونجريسيونال_ديستريكت": "census.core.Client.state_congressional_district",
    "سينسوس_كور_كلينت_حالة_ليجيسلاتيف_ديستريكت_لوير": "census.core.Client.state_legislative_district_lower",
    "سينسوس_كور_كلينت_حالة_ليجيسلاتيف_ديستريكت_وبير": "census.core.Client.state_legislative_district_upper",
    "سينسوس_كور_كلينت_فيلدس": "census.core.Client.fields",
    "سينسوس_كور_كلينت_كومبينيد_ستاتيستيكال_اري": "census.core.Client.combined_statistical_area",
    "سينسوس_كور_كلينت_كويري": "census.core.Client.query",
    "سينسوس_كور_كلينت_مسا": "census.core.Client.msa",
    "سينسوس_كور_كلينت_وس": "census.core.Client.us",
    "سينسوس_كور_ميرج": "census.core.merge",
    "سينسوس_كور_ونسوبورتيد_سنة_استثناء": "census.core.UnsupportedYearException",
}

CENSUS_CONSTS = {
    "سينسوس_ALL": "census.ALL",
    "سينسوس_كور_ALL": "census.core.ALL",
    "سينسوس_كور_سينسوس_ALL": "census.core.Census.ALL",
}

IMPORT_MODULES = ['census', 'census.core']
IMPORT_CHECK = r"(?<![\w.])(?:census)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CENSUS_HELP = [
    "# census - مكتبة census للغة APL",
]

_CENSUS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _census_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CENSUS_CONSTS:
        return CENSUS_CONSTS[word]
    if word in CENSUS_FUNCS:
        return CENSUS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CENSUS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CENSUS_TOKEN.sub(_census_replace, text)
