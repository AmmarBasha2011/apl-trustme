"""مولّد تلقائياً — مكتبة trustme لـ APL.

مكتبة trustme للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية trustme، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

TRUSTME_FUNCS = {
    "تروستم_CA": "trustme.CA",
    "تروستم_CA_إنشاء_تشيلد_كا": "trustme.CA.create_child_ca",
    "تروستم_CA_فروم_بيم": "trustme.CA.from_pem",
    "تروستم_CA_كونفيجور_تروست": "trustme.CA.configure_trust",
    "تروستم_CA_يسوي_سيرت": "trustme.CA.issue_cert",
    "تروستم_CA_يسوي_سيرفير_سيرت": "trustme.CA.issue_server_cert",
    "تروستم_بلوب": "trustme.Blob",
    "تروستم_بلوب_اكتب_إلى_مسار": "trustme.Blob.write_to_path",
    "تروستم_بلوب_بايتات": "trustme.Blob.bytes",
    "تروستم_بلوب_تيمبفيل": "trustme.Blob.tempfile",
    "تروستم_عشوائي_نص": "trustme.random_text",
    "تروستم_ليف_سيرت": "trustme.LeafCert",
    "تروستم_ليف_سيرت_كونفيجور_سيرت": "trustme.LeafCert.configure_cert",
    "تروستم_مفتاح_نوع": "trustme.KeyType",
}

TRUSTME_CONSTS = {
    "تروستم_TYPE_تشيكينج": "trustme.TYPE_CHECKING",
}

IMPORT_MODULES = ['trustme']
IMPORT_CHECK = r"(?<![\w.])(?:trustme)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

TRUSTME_HELP = [
    "# trustme - مكتبة trustme للغة APL",
]

_TRUSTME_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _trustme_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in TRUSTME_CONSTS:
        return TRUSTME_CONSTS[word]
    if word in TRUSTME_FUNCS:
        return TRUSTME_FUNCS[word] + (open_paren or "")
    return match.group(0)


def TRUSTME_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _TRUSTME_TOKEN.sub(_trustme_replace, text)
