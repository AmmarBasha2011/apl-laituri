"""مولّد تلقائياً — مكتبة laituri لـ APL.

مكتبة laituri للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية laituri، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

LAITURI_FUNCS = {
    "ليتوري_دوكير_كريدينتيال_ماناجير_جلب_كريدينتيال_ماناجير": "laituri.docker.credential_manager.get_credential_manager",
    "ليتوري_دوكير_كريدينتيال_ماناجير_دوكير_ف_1_جلب_دوكير_كوماند": "laituri.docker.credential_manager.docker_v1.get_docker_command",
    "ليتوري_دوكير_كريدينتيال_ماناجير_دوكير_ف_1_دوكير_ف_1_كريدينتيال_ماناجير": "laituri.docker.credential_manager.docker_v1.docker_v1_credential_manager",
    "ليتوري_دوكير_كريدينتيال_ماناجير_دوكير_ف_1_دوكير_لوجاوت": "laituri.docker.credential_manager.docker_v1.docker_logout",
    "ليتوري_دوكير_كريدينتيال_ماناجير_دوكير_ف_1_دوكير_لوجين": "laituri.docker.credential_manager.docker_v1.docker_login",
    "ليتوري_دوكير_كريدينتيال_ماناجير_دومي_جلب_دومي_كريدينتيال_ماناجير": "laituri.docker.credential_manager.dummy.get_dummy_credential_manager",
    "ليتوري_دوكير_كريدينتيال_ماناجير_دومي_دومي_كريدينتيال_ماناجير": "laituri.docker.credential_manager.dummy.dummy_credential_manager",
    "ليتوري_دوكير_كريدينتيال_ماناجير_ريجيستري_كريدينتيالس_رد_نداء_ف_1_ريجيستري_كريدينتيالس_رد_نداء_ف_1_كريدينتيال_ماناجير": "laituri.docker.credential_manager.registry_credentials_callback_v1.registry_credentials_callback_v1_credential_manager",
    "ليتوري_دوكير_كريدينتيال_ماناجير_ريجيستري_كريدينتيالس_رد_نداء_ف_1_فيتش_دوكير_كريدينتيالس": "laituri.docker.credential_manager.registry_credentials_callback_v1.fetch_docker_credentials",
    "ليتوري_دوكير_كريدينتيال_ماناجير_يرورس_ECR_لوجين_فيليد": "laituri.docker.credential_manager.errors.ECRLoginFailed",
    "ليتوري_دوكير_كريدينتيال_ماناجير_يرورس_دوكير_لوجين_فيليد": "laituri.docker.credential_manager.errors.DockerLoginFailed",
    "ليتوري_دوكير_كريدينتيال_ماناجير_يرورس_رد_نداء_فيليد": "laituri.docker.credential_manager.errors.CallbackFailed",
    "ليتوري_دوكير_كريدينتيال_ماناجير_يرورس_رد_نداء_فيليد_جلب_رد_نداء_ريسبونس": "laituri.docker.credential_manager.errors.CallbackFailed.get_callback_response",
    "ليتوري_دوكير_كريدينتيال_ماناجير_يرورس_ينفاليد_دوكير_كوماند": "laituri.docker.credential_manager.errors.InvalidDockerCommand",
    "ليتوري_دوكير_كريدينتيال_ماناجير_يكر_ويث_رول_ف_1_جلب_رول_كريدينتيالس_فروم_ينستانك_ميتاداتا": "laituri.docker.credential_manager.ecr_with_role_v1.get_role_credentials_from_instance_metadata",
    "ليتوري_دوكير_كريدينتيال_ماناجير_يكر_ويث_رول_ف_1_يكر_ويث_رول_ف_1_كريدينتيال_ماناجير": "laituri.docker.credential_manager.ecr_with_role_v1.ecr_with_role_v1_credential_manager",
    "ليتوري_وتيلس_إعادة_محاولة_إعادة_محاولة": "laituri.utils.retry.retry",
    "ليتوري_وتيلس_إعادة_محاولة_ماك_ريترينج": "laituri.utils.retry.make_retrying",
    "ليتوري_وتيلس_يماجيس_جلب_يماج_هوستنام": "laituri.utils.images.get_image_hostname",
    "ليتوري_يرورس_ليتوري_خطأ": "laituri.errors.LaituriError",
}

LAITURI_CONSTS = {
    "ليتوري_سيتينجس_دوكير_كوماند": "laituri.settings.DOCKER_COMMAND",
    "ليتوري_سيتينجس_دوكير_مهلة": "laituri.settings.DOCKER_TIMEOUT",
}

IMPORT_MODULES = ['laituri', 'laituri.docker.credential_manager', 'laituri.docker.credential_manager.docker_v1', 'laituri.docker.credential_manager.dummy', 'laituri.docker.credential_manager.ecr_with_role_v1', 'laituri.docker.credential_manager.errors', 'laituri.docker.credential_manager.registry_credentials_callback_v1', 'laituri.errors', 'laituri.settings', 'laituri.utils.images', 'laituri.utils.retry']
IMPORT_CHECK = r"(?<![\w.])(?:laituri)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

LAITURI_HELP = [
    "# laituri - مكتبة laituri للغة APL",
]

_LAITURI_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _laituri_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in LAITURI_CONSTS:
        return LAITURI_CONSTS[word]
    if word in LAITURI_FUNCS:
        return LAITURI_FUNCS[word] + (open_paren or "")
    return match.group(0)


def LAITURI_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _LAITURI_TOKEN.sub(_laituri_replace, text)
