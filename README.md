# مكتبة elizaos_plugin_planning للغة APL

مكتبة elizaos_plugin_planning للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `elizaos_plugin_planning`.

## التثبيت

```
عمار مكتبة تحميل elizaos_plugin_planning
```

أو من داخل مشروعك:

```apl
استورد elizaos_plugin_planning
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `elizaos_plugin_planning`، فلازم تكون متسطبة:

```
pip install elizaos-plugin-planning
```

## الكلمات اللي بتضيفها

**62 عنصراً عربياً** (الدوال: 43، الثوابت: 19).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `يليزاوس_بلوجين_بلانينج_أنواع_بلان` | `elizaos_plugin_planning.types.Plan` | دالة |
| `يليزاوس_بلوجين_بلانينج_أنواع_بلان_ستاتوس` | `elizaos_plugin_planning.types.PlanStatus` | دالة |
| `يليزاوس_بلوجين_بلانينج_أنواع_بلان_قاموس` | `elizaos_plugin_planning.types.PlanDict` | دالة |
| `يليزاوس_بلوجين_بلانينج_أنواع_تاسك` | `elizaos_plugin_planning.types.Task` | دالة |
| `يليزاوس_بلوجين_بلانينج_أنواع_تاسك_ستاتوس` | `elizaos_plugin_planning.types.TaskStatus` | دالة |
| `يليزاوس_بلوجين_بلانينج_أنواع_تاسك_قاموس` | `elizaos_plugin_planning.types.TaskDict` | دالة |
| `يليزاوس_بلوجين_بلانينج_أنواع_جلب_بلان_بروجريس` | `elizaos_plugin_planning.types.get_plan_progress` | دالة |
| `يليزاوس_بلوجين_بلانينج_أنواع_جينيرات_بلان_يد` | `elizaos_plugin_planning.types.generate_plan_id` | دالة |
| `يليزاوس_بلوجين_بلانينج_أنواع_جينيرات_تاسك_يد` | `elizaos_plugin_planning.types.generate_task_id` | دالة |
| `يليزاوس_بلوجين_بلانينج_أنواع_ديكود_بلان` | `elizaos_plugin_planning.types.decode_plan` | دالة |
| `يليزاوس_بلوجين_بلانينج_أنواع_فورمات_بلان` | `elizaos_plugin_planning.types.format_plan` | دالة |
| `يليزاوس_بلوجين_بلانينج_أنواع_ينكود_بلان` | `elizaos_plugin_planning.types.encode_plan` | دالة |
| `يليزاوس_بلوجين_بلانينج_اكتيونس_أساس_إنشاء_اكتيون` | `elizaos_plugin_planning.actions.base.create_action` | دالة |
| `يليزاوس_بلوجين_بلانينج_اكتيونس_أساس_اكتيون` | `elizaos_plugin_planning.actions.base.Action` | دالة |
| `يليزاوس_بلوجين_بلانينج_اكتيونس_أساس_اكتيون_نتيجة` | `elizaos_plugin_planning.actions.base.ActionResult` | دالة |
| `يليزاوس_بلوجين_بلانينج_اكتيونس_أساس_اكتيون_يكسامبل` | `elizaos_plugin_planning.actions.base.ActionExample` | دالة |
| `يليزاوس_بلوجين_بلانينج_اكتيونس_أساس_جلب_ميموريس_بارامس` | `elizaos_plugin_planning.actions.base.GetMemoriesParams` | دالة |
| `يليزاوس_بلوجين_بلانينج_اكتيونس_أساس_حالة` | `elizaos_plugin_planning.actions.base.State` | دالة |
| `يليزاوس_بلوجين_بلانينج_اكتيونس_أساس_رونتيم_بروتوكول` | `elizaos_plugin_planning.actions.base.RuntimeProtocol` | دالة |
| `يليزاوس_بلوجين_بلانينج_اكتيونس_أساس_رونتيم_بروتوكول_إنشاء_ميموري` | `elizaos_plugin_planning.actions.base.RuntimeProtocol.create_memory` | دالة |
| `يليزاوس_بلوجين_بلانينج_اكتيونس_أساس_رونتيم_بروتوكول_احذف_ميموري` | `elizaos_plugin_planning.actions.base.RuntimeProtocol.delete_memory` | دالة |
| `يليزاوس_بلوجين_بلانينج_اكتيونس_أساس_رونتيم_بروتوكول_جلب_سيتينج` | `elizaos_plugin_planning.actions.base.RuntimeProtocol.get_setting` | دالة |
| `يليزاوس_بلوجين_بلانينج_اكتيونس_أساس_رونتيم_بروتوكول_جلب_سيرفيك` | `elizaos_plugin_planning.actions.base.RuntimeProtocol.get_service` | دالة |
| `يليزاوس_بلوجين_بلانينج_اكتيونس_أساس_رونتيم_بروتوكول_جلب_ميموريس` | `elizaos_plugin_planning.actions.base.RuntimeProtocol.get_memories` | دالة |
| `يليزاوس_بلوجين_بلانينج_اكتيونس_أساس_رونتيم_بروتوكول_حدّث_ميموري` | `elizaos_plugin_planning.actions.base.RuntimeProtocol.update_memory` | دالة |
| `يليزاوس_بلوجين_بلانينج_اكتيونس_أساس_رونتيم_بروتوكول_وس_موديل` | `elizaos_plugin_planning.actions.base.RuntimeProtocol.use_model` | دالة |
| `يليزاوس_بلوجين_بلانينج_اكتيونس_أساس_ميموري` | `elizaos_plugin_planning.actions.base.Memory` | دالة |
| `يليزاوس_بلوجين_بلانينج_اكتيونس_أساس_ميموري_كونتينت` | `elizaos_plugin_planning.actions.base.MemoryContent` | دالة |
| `يليزاوس_بلوجين_بلانينج_اكتيونس_إنشاء_بلان_فاليدات` | `elizaos_plugin_planning.actions.create_plan.validate` | دالة |
| `يليزاوس_بلوجين_بلانينج_اكتيونس_إنشاء_بلان_هاندلير` | `elizaos_plugin_planning.actions.create_plan.handler` | دالة |
| `يليزاوس_بلوجين_بلانينج_اكتيونس_جلب_بلان_فاليدات` | `elizaos_plugin_planning.actions.get_plan.validate` | دالة |
| `يليزاوس_بلوجين_بلانينج_اكتيونس_جلب_بلان_هاندلير` | `elizaos_plugin_planning.actions.get_plan.handler` | دالة |
| `يليزاوس_بلوجين_بلانينج_اكتيونس_حدّث_بلان_فاليدات` | `elizaos_plugin_planning.actions.update_plan.validate` | دالة |
| `يليزاوس_بلوجين_بلانينج_اكتيونس_حدّث_بلان_هاندلير` | `elizaos_plugin_planning.actions.update_plan.handler` | دالة |
| `يليزاوس_بلوجين_بلانينج_اكتيونس_كومبليت_تاسك_فاليدات` | `elizaos_plugin_planning.actions.complete_task.validate` | دالة |
| `يليزاوس_بلوجين_بلانينج_اكتيونس_كومبليت_تاسك_هاندلير` | `elizaos_plugin_planning.actions.complete_task.handler` | دالة |
| `يليزاوس_بلوجين_بلانينج_بروفيديرس_أساس_بروفيدير` | `elizaos_plugin_planning.providers.base.Provider` | دالة |
| `يليزاوس_بلوجين_بلانينج_بروفيديرس_أساس_بروفيدير_نتيجة` | `elizaos_plugin_planning.providers.base.ProviderResult` | دالة |
| `يليزاوس_بلوجين_بلانينج_بروفيديرس_أساس_رونتيم_بروتوكول` | `elizaos_plugin_planning.providers.base.RuntimeProtocol` | دالة |
| `يليزاوس_بلوجين_بلانينج_بروفيديرس_أساس_رونتيم_بروتوكول_جلب_سيرفيك` | `elizaos_plugin_planning.providers.base.RuntimeProtocol.get_service` | دالة |
| `يليزاوس_بلوجين_بلانينج_بروفيديرس_أساس_رونتيم_بروتوكول_جلب_ميموري_ماناجير` | `elizaos_plugin_planning.providers.base.RuntimeProtocol.get_memory_manager` | دالة |
| `يليزاوس_بلوجين_بلانينج_بروفيديرس_بلان_ستاتوس_جلب_بلان_ستاتوس` | `elizaos_plugin_planning.providers.plan_status.get_plan_status` | دالة |
| `يليزاوس_بلوجين_بلانينج_بلوجين_بلوجين` | `elizaos_plugin_planning.plugin.Plugin` | دالة |
| `يليزاوس_بلوجين_بلانينج_PLAN_ساورك` | `elizaos_plugin_planning.PLAN_SOURCE` | ثابت |
| `يليزاوس_بلوجين_بلانينج_أنواع_PLAN_ساورك` | `elizaos_plugin_planning.types.PLAN_SOURCE` | ثابت |
| `يليزاوس_بلوجين_بلانينج_أنواع_بلان_ستاتوس_DRAFT` | `elizaos_plugin_planning.types.PlanStatus.DRAFT` | ثابت |
| `يليزاوس_بلوجين_بلانينج_أنواع_بلان_ستاتوس_ارتشيفيد` | `elizaos_plugin_planning.types.PlanStatus.ARCHIVED` | ثابت |
| `يليزاوس_بلوجين_بلانينج_أنواع_بلان_ستاتوس_اكتيف` | `elizaos_plugin_planning.types.PlanStatus.ACTIVE` | ثابت |
| `يليزاوس_بلوجين_بلانينج_أنواع_بلان_ستاتوس_كومبليتيد` | `elizaos_plugin_planning.types.PlanStatus.COMPLETED` | ثابت |
| `يليزاوس_بلوجين_بلانينج_أنواع_بلوجين_PLANS_TABLE` | `elizaos_plugin_planning.types.PLUGIN_PLANS_TABLE` | ثابت |
| `يليزاوس_بلوجين_بلانينج_أنواع_تاسك_ستاتوس_IN_بروجريس` | `elizaos_plugin_planning.types.TaskStatus.IN_PROGRESS` | ثابت |
| `يليزاوس_بلوجين_بلانينج_أنواع_تاسك_ستاتوس_بيندينج` | `elizaos_plugin_planning.types.TaskStatus.PENDING` | ثابت |
| `يليزاوس_بلوجين_بلانينج_أنواع_تاسك_ستاتوس_كانسيليد` | `elizaos_plugin_planning.types.TaskStatus.CANCELLED` | ثابت |
| `يليزاوس_بلوجين_بلانينج_أنواع_تاسك_ستاتوس_كومبليتيد` | `elizaos_plugin_planning.types.TaskStatus.COMPLETED` | ثابت |
| `يليزاوس_بلوجين_بلانينج_اكتيونس_إنشاء_بلان_PLAN_ساورك` | `elizaos_plugin_planning.actions.create_plan.PLAN_SOURCE` | ثابت |
| `يليزاوس_بلوجين_بلانينج_اكتيونس_جلب_بلان_PLAN_ساورك` | `elizaos_plugin_planning.actions.get_plan.PLAN_SOURCE` | ثابت |
| `يليزاوس_بلوجين_بلانينج_اكتيونس_جلب_بلان_بلوجين_PLANS_TABLE` | `elizaos_plugin_planning.actions.get_plan.PLUGIN_PLANS_TABLE` | ثابت |
| `يليزاوس_بلوجين_بلانينج_اكتيونس_حدّث_بلان_PLAN_ساورك` | `elizaos_plugin_planning.actions.update_plan.PLAN_SOURCE` | ثابت |
| `يليزاوس_بلوجين_بلانينج_اكتيونس_كومبليت_تاسك_PLAN_ساورك` | `elizaos_plugin_planning.actions.complete_task.PLAN_SOURCE` | ثابت |
| `يليزاوس_بلوجين_بلانينج_اكتيونس_كومبليت_تاسك_بلوجين_PLANS_TABLE` | `elizaos_plugin_planning.actions.complete_task.PLUGIN_PLANS_TABLE` | ثابت |
| `يليزاوس_بلوجين_بلانينج_بروفيديرس_بلان_ستاتوس_PLAN_ساورك` | `elizaos_plugin_planning.providers.plan_status.PLAN_SOURCE` | ثابت |
| `يليزاوس_بلوجين_بلانينج_بروفيديرس_بلان_ستاتوس_بلوجين_PLANS_TABLE` | `elizaos_plugin_planning.providers.plan_status.PLUGIN_PLANS_TABLE` | ثابت |
