"""مولّد تلقائياً — مكتبة mqpipeline لـ APL.

مكتبة mqpipeline للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية mqpipeline، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MQPIPELINE_FUNCS = {
    "مقبيبيلين_إعداد_MQ_بيبيلين_إعداد": "mqpipeline.config.MQPipelineConfig",
    "مقبيبيلين_إعداد_MQ_بيبيلين_إعداد_فروم_ينف_مفاتيح": "mqpipeline.config.MQPipelineConfig.from_env_keys",
    "مقبيبيلين_بيبيلين_MQ_بيبيلين": "mqpipeline.pipeline.MQPipeline",
    "مقبيبيلين_بيبيلين_MQ_بيبيلين_إيقاف": "mqpipeline.pipeline.MQPipeline.stop",
    "مقبيبيلين_بيبيلين_MQ_بيبيلين_اربط": "mqpipeline.pipeline.MQPipeline.join",
    "مقبيبيلين_بيبيلين_MQ_بيبيلين_بدء": "mqpipeline.pipeline.MQPipeline.start",
}

MQPIPELINE_CONSTS = {
}

IMPORT_MODULES = ['mqpipeline', 'mqpipeline.config', 'mqpipeline.pipeline']
IMPORT_CHECK = r"(?<![\w.])(?:mqpipeline)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MQPIPELINE_HELP = [
    "# mqpipeline - مكتبة mqpipeline للغة APL",
]

_MQPIPELINE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _mqpipeline_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MQPIPELINE_CONSTS:
        return MQPIPELINE_CONSTS[word]
    if word in MQPIPELINE_FUNCS:
        return MQPIPELINE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MQPIPELINE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MQPIPELINE_TOKEN.sub(_mqpipeline_replace, text)
