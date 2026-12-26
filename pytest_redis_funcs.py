"""مولّد تلقائياً — مكتبة pytest_redis لـ APL.

مكتبة pytest_redis للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pytest_redis، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYTEST_REDIS_FUNCS = {
    "مكتبة_إعداد_جلب_إعداد": "pytest_redis.config.get_config",
    "مكتبة_إعداد_ريديس_إعداد": "pytest_redis.config.RedisConfig",
    "مكتبة_استثناء_ريديس_ميسكونفيجوريد": "pytest_redis.exception.RedisMisconfigured",
    "مكتبة_استثناء_ريديس_ونسوبورتيد": "pytest_redis.exception.RedisUnsupported",
    "مكتبة_استثناء_ونيكس_سوكيت_تو_لونج": "pytest_redis.exception.UnixSocketTooLong",
    "مكتبة_بلوجين_بيتيست_ادوبتيون": "pytest_redis.plugin.pytest_addoption",
    "مكتبة_فاكتوريس_بروك_ريديس_بروك": "pytest_redis.factories.proc.redis_proc",
    "مكتبة_فاكتوريس_كلينت_اسينك_ريديسدب_اسينك": "pytest_redis.factories.client_async.redisdb_async",
    "مكتبة_فاكتوريس_كلينت_اسينك_ينستاليد": "pytest_redis.factories.client_async.installed",
    "مكتبة_فاكتوريس_كلينت_ريديسدب": "pytest_redis.factories.client.redisdb",
    "مكتبة_فاكتوريس_نوبروك_ريديس_نوبروك": "pytest_redis.factories.noproc.redis_noproc",
    "مكتبة_يكسيكوتور_بروسيس_ريديس_يكسيكوتور": "pytest_redis.executor.process.RedisExecutor",
    "مكتبة_يكسيكوتور_بروسيس_ريديس_يكسيكوتور_بدء": "pytest_redis.executor.process.RedisExecutor.start",
    "مكتبة_يكسيكوتور_بروسيس_يكستراكت_فيرسيون": "pytest_redis.executor.process.extract_version",
    "مكتبة_يكسيكوتور_نوب_نوب_ريديس": "pytest_redis.executor.noop.NoopRedis",
    "مكتبة_يكسيكوتور_نوب_نوب_ريديس_بدء": "pytest_redis.executor.noop.NoopRedis.start",
    "مكتبة_يكسيكوتور_نوب_نوب_ريديس_ريديس_افيلابل": "pytest_redis.executor.noop.NoopRedis.redis_available",
}

PYTEST_REDIS_CONSTS = {
    "مكتبة_يكسيكوتور_بروسيس_MAX_ونيكسوكيت": "pytest_redis.executor.process.MAX_UNIXSOCKET",
}

IMPORT_MODULES = ['pytest_redis', 'pytest_redis.config', 'pytest_redis.exception', 'pytest_redis.executor.noop', 'pytest_redis.executor.process', 'pytest_redis.factories.client', 'pytest_redis.factories.client_async', 'pytest_redis.factories.noproc', 'pytest_redis.factories.proc', 'pytest_redis.plugin']
IMPORT_CHECK = r"(?<![\w.])(?:pytest_redis)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYTEST_REDIS_HELP = [
    "# pytest_redis - مكتبة pytest_redis للغة APL",
]

_PYTEST_REDIS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pytest_redis_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYTEST_REDIS_CONSTS:
        return PYTEST_REDIS_CONSTS[word]
    if word in PYTEST_REDIS_FUNCS:
        return PYTEST_REDIS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYTEST_REDIS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYTEST_REDIS_TOKEN.sub(_pytest_redis_replace, text)
