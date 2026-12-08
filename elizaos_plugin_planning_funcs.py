"""مولّد تلقائياً — مكتبة elizaos_plugin_planning لـ APL.

مكتبة elizaos_plugin_planning للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية elizaos_plugin_planning، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ELIZAOS_PLUGIN_PLANNING_FUNCS = {
    "يليزاوس_بلوجين_بلانينج_أنواع_بلان": "elizaos_plugin_planning.types.Plan",
    "يليزاوس_بلوجين_بلانينج_أنواع_بلان_ستاتوس": "elizaos_plugin_planning.types.PlanStatus",
    "يليزاوس_بلوجين_بلانينج_أنواع_بلان_قاموس": "elizaos_plugin_planning.types.PlanDict",
    "يليزاوس_بلوجين_بلانينج_أنواع_تاسك": "elizaos_plugin_planning.types.Task",
    "يليزاوس_بلوجين_بلانينج_أنواع_تاسك_ستاتوس": "elizaos_plugin_planning.types.TaskStatus",
    "يليزاوس_بلوجين_بلانينج_أنواع_تاسك_قاموس": "elizaos_plugin_planning.types.TaskDict",
    "يليزاوس_بلوجين_بلانينج_أنواع_جلب_بلان_بروجريس": "elizaos_plugin_planning.types.get_plan_progress",
    "يليزاوس_بلوجين_بلانينج_أنواع_جينيرات_بلان_يد": "elizaos_plugin_planning.types.generate_plan_id",
    "يليزاوس_بلوجين_بلانينج_أنواع_جينيرات_تاسك_يد": "elizaos_plugin_planning.types.generate_task_id",
    "يليزاوس_بلوجين_بلانينج_أنواع_ديكود_بلان": "elizaos_plugin_planning.types.decode_plan",
    "يليزاوس_بلوجين_بلانينج_أنواع_فورمات_بلان": "elizaos_plugin_planning.types.format_plan",
    "يليزاوس_بلوجين_بلانينج_أنواع_ينكود_بلان": "elizaos_plugin_planning.types.encode_plan",
    "يليزاوس_بلوجين_بلانينج_اكتيونس_أساس_إنشاء_اكتيون": "elizaos_plugin_planning.actions.base.create_action",
    "يليزاوس_بلوجين_بلانينج_اكتيونس_أساس_اكتيون": "elizaos_plugin_planning.actions.base.Action",
    "يليزاوس_بلوجين_بلانينج_اكتيونس_أساس_اكتيون_نتيجة": "elizaos_plugin_planning.actions.base.ActionResult",
    "يليزاوس_بلوجين_بلانينج_اكتيونس_أساس_اكتيون_يكسامبل": "elizaos_plugin_planning.actions.base.ActionExample",
    "يليزاوس_بلوجين_بلانينج_اكتيونس_أساس_جلب_ميموريس_بارامس": "elizaos_plugin_planning.actions.base.GetMemoriesParams",
    "يليزاوس_بلوجين_بلانينج_اكتيونس_أساس_حالة": "elizaos_plugin_planning.actions.base.State",
    "يليزاوس_بلوجين_بلانينج_اكتيونس_أساس_رونتيم_بروتوكول": "elizaos_plugin_planning.actions.base.RuntimeProtocol",
    "يليزاوس_بلوجين_بلانينج_اكتيونس_أساس_رونتيم_بروتوكول_إنشاء_ميموري": "elizaos_plugin_planning.actions.base.RuntimeProtocol.create_memory",
    "يليزاوس_بلوجين_بلانينج_اكتيونس_أساس_رونتيم_بروتوكول_احذف_ميموري": "elizaos_plugin_planning.actions.base.RuntimeProtocol.delete_memory",
    "يليزاوس_بلوجين_بلانينج_اكتيونس_أساس_رونتيم_بروتوكول_جلب_سيتينج": "elizaos_plugin_planning.actions.base.RuntimeProtocol.get_setting",
    "يليزاوس_بلوجين_بلانينج_اكتيونس_أساس_رونتيم_بروتوكول_جلب_سيرفيك": "elizaos_plugin_planning.actions.base.RuntimeProtocol.get_service",
    "يليزاوس_بلوجين_بلانينج_اكتيونس_أساس_رونتيم_بروتوكول_جلب_ميموريس": "elizaos_plugin_planning.actions.base.RuntimeProtocol.get_memories",
    "يليزاوس_بلوجين_بلانينج_اكتيونس_أساس_رونتيم_بروتوكول_حدّث_ميموري": "elizaos_plugin_planning.actions.base.RuntimeProtocol.update_memory",
    "يليزاوس_بلوجين_بلانينج_اكتيونس_أساس_رونتيم_بروتوكول_وس_موديل": "elizaos_plugin_planning.actions.base.RuntimeProtocol.use_model",
    "يليزاوس_بلوجين_بلانينج_اكتيونس_أساس_ميموري": "elizaos_plugin_planning.actions.base.Memory",
    "يليزاوس_بلوجين_بلانينج_اكتيونس_أساس_ميموري_كونتينت": "elizaos_plugin_planning.actions.base.MemoryContent",
    "يليزاوس_بلوجين_بلانينج_اكتيونس_إنشاء_بلان_فاليدات": "elizaos_plugin_planning.actions.create_plan.validate",
    "يليزاوس_بلوجين_بلانينج_اكتيونس_إنشاء_بلان_هاندلير": "elizaos_plugin_planning.actions.create_plan.handler",
    "يليزاوس_بلوجين_بلانينج_اكتيونس_جلب_بلان_فاليدات": "elizaos_plugin_planning.actions.get_plan.validate",
    "يليزاوس_بلوجين_بلانينج_اكتيونس_جلب_بلان_هاندلير": "elizaos_plugin_planning.actions.get_plan.handler",
    "يليزاوس_بلوجين_بلانينج_اكتيونس_حدّث_بلان_فاليدات": "elizaos_plugin_planning.actions.update_plan.validate",
    "يليزاوس_بلوجين_بلانينج_اكتيونس_حدّث_بلان_هاندلير": "elizaos_plugin_planning.actions.update_plan.handler",
    "يليزاوس_بلوجين_بلانينج_اكتيونس_كومبليت_تاسك_فاليدات": "elizaos_plugin_planning.actions.complete_task.validate",
    "يليزاوس_بلوجين_بلانينج_اكتيونس_كومبليت_تاسك_هاندلير": "elizaos_plugin_planning.actions.complete_task.handler",
    "يليزاوس_بلوجين_بلانينج_بروفيديرس_أساس_بروفيدير": "elizaos_plugin_planning.providers.base.Provider",
    "يليزاوس_بلوجين_بلانينج_بروفيديرس_أساس_بروفيدير_نتيجة": "elizaos_plugin_planning.providers.base.ProviderResult",
    "يليزاوس_بلوجين_بلانينج_بروفيديرس_أساس_رونتيم_بروتوكول": "elizaos_plugin_planning.providers.base.RuntimeProtocol",
    "يليزاوس_بلوجين_بلانينج_بروفيديرس_أساس_رونتيم_بروتوكول_جلب_سيرفيك": "elizaos_plugin_planning.providers.base.RuntimeProtocol.get_service",
    "يليزاوس_بلوجين_بلانينج_بروفيديرس_أساس_رونتيم_بروتوكول_جلب_ميموري_ماناجير": "elizaos_plugin_planning.providers.base.RuntimeProtocol.get_memory_manager",
    "يليزاوس_بلوجين_بلانينج_بروفيديرس_بلان_ستاتوس_جلب_بلان_ستاتوس": "elizaos_plugin_planning.providers.plan_status.get_plan_status",
    "يليزاوس_بلوجين_بلانينج_بلوجين_بلوجين": "elizaos_plugin_planning.plugin.Plugin",
}

ELIZAOS_PLUGIN_PLANNING_CONSTS = {
    "يليزاوس_بلوجين_بلانينج_PLAN_ساورك": "elizaos_plugin_planning.PLAN_SOURCE",
    "يليزاوس_بلوجين_بلانينج_أنواع_PLAN_ساورك": "elizaos_plugin_planning.types.PLAN_SOURCE",
    "يليزاوس_بلوجين_بلانينج_أنواع_بلان_ستاتوس_DRAFT": "elizaos_plugin_planning.types.PlanStatus.DRAFT",
    "يليزاوس_بلوجين_بلانينج_أنواع_بلان_ستاتوس_ارتشيفيد": "elizaos_plugin_planning.types.PlanStatus.ARCHIVED",
    "يليزاوس_بلوجين_بلانينج_أنواع_بلان_ستاتوس_اكتيف": "elizaos_plugin_planning.types.PlanStatus.ACTIVE",
    "يليزاوس_بلوجين_بلانينج_أنواع_بلان_ستاتوس_كومبليتيد": "elizaos_plugin_planning.types.PlanStatus.COMPLETED",
    "يليزاوس_بلوجين_بلانينج_أنواع_بلوجين_PLANS_TABLE": "elizaos_plugin_planning.types.PLUGIN_PLANS_TABLE",
    "يليزاوس_بلوجين_بلانينج_أنواع_تاسك_ستاتوس_IN_بروجريس": "elizaos_plugin_planning.types.TaskStatus.IN_PROGRESS",
    "يليزاوس_بلوجين_بلانينج_أنواع_تاسك_ستاتوس_بيندينج": "elizaos_plugin_planning.types.TaskStatus.PENDING",
    "يليزاوس_بلوجين_بلانينج_أنواع_تاسك_ستاتوس_كانسيليد": "elizaos_plugin_planning.types.TaskStatus.CANCELLED",
    "يليزاوس_بلوجين_بلانينج_أنواع_تاسك_ستاتوس_كومبليتيد": "elizaos_plugin_planning.types.TaskStatus.COMPLETED",
    "يليزاوس_بلوجين_بلانينج_اكتيونس_إنشاء_بلان_PLAN_ساورك": "elizaos_plugin_planning.actions.create_plan.PLAN_SOURCE",
    "يليزاوس_بلوجين_بلانينج_اكتيونس_جلب_بلان_PLAN_ساورك": "elizaos_plugin_planning.actions.get_plan.PLAN_SOURCE",
    "يليزاوس_بلوجين_بلانينج_اكتيونس_جلب_بلان_بلوجين_PLANS_TABLE": "elizaos_plugin_planning.actions.get_plan.PLUGIN_PLANS_TABLE",
    "يليزاوس_بلوجين_بلانينج_اكتيونس_حدّث_بلان_PLAN_ساورك": "elizaos_plugin_planning.actions.update_plan.PLAN_SOURCE",
    "يليزاوس_بلوجين_بلانينج_اكتيونس_كومبليت_تاسك_PLAN_ساورك": "elizaos_plugin_planning.actions.complete_task.PLAN_SOURCE",
    "يليزاوس_بلوجين_بلانينج_اكتيونس_كومبليت_تاسك_بلوجين_PLANS_TABLE": "elizaos_plugin_planning.actions.complete_task.PLUGIN_PLANS_TABLE",
    "يليزاوس_بلوجين_بلانينج_بروفيديرس_بلان_ستاتوس_PLAN_ساورك": "elizaos_plugin_planning.providers.plan_status.PLAN_SOURCE",
    "يليزاوس_بلوجين_بلانينج_بروفيديرس_بلان_ستاتوس_بلوجين_PLANS_TABLE": "elizaos_plugin_planning.providers.plan_status.PLUGIN_PLANS_TABLE",
}

IMPORT_MODULES = ['elizaos_plugin_planning', 'elizaos_plugin_planning.actions.base', 'elizaos_plugin_planning.actions.complete_task', 'elizaos_plugin_planning.actions.create_plan', 'elizaos_plugin_planning.actions.get_plan', 'elizaos_plugin_planning.actions.update_plan', 'elizaos_plugin_planning.plugin', 'elizaos_plugin_planning.providers.base', 'elizaos_plugin_planning.providers.plan_status', 'elizaos_plugin_planning.types']
IMPORT_CHECK = r"(?<![\w.])(?:elizaos_plugin_planning)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ELIZAOS_PLUGIN_PLANNING_HELP = [
    "# elizaos_plugin_planning - مكتبة elizaos_plugin_planning للغة APL",
]

_ELIZAOS_PLUGIN_PLANNING_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _elizaos_plugin_planning_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ELIZAOS_PLUGIN_PLANNING_CONSTS:
        return ELIZAOS_PLUGIN_PLANNING_CONSTS[word]
    if word in ELIZAOS_PLUGIN_PLANNING_FUNCS:
        return ELIZAOS_PLUGIN_PLANNING_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ELIZAOS_PLUGIN_PLANNING_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ELIZAOS_PLUGIN_PLANNING_TOKEN.sub(_elizaos_plugin_planning_replace, text)
