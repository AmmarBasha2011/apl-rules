Last updated: 2026-12-05

# مكتبة rules للغة APL

مكتبة rules للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `rules`.

## التثبيت

```
عمار مكتبة تحميل rules
```

أو من داخل مشروعك:

```apl
استورد rules
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `rules`، فلازم تكون متسطبة:

```
pip install rules
```

## الكلمات اللي بتضيفها

**45 عنصراً عربياً** (الدوال: 45، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `روليس_ابس_اوتوديسكوفير_روليس_إعداد` | `rules.apps.AutodiscoverRulesConfig` | دالة |
| `روليس_ابس_اوتوديسكوفير_روليس_إعداد_ريدي` | `rules.apps.AutodiscoverRulesConfig.ready` | دالة |
| `روليس_ابس_روليس_إعداد` | `rules.apps.RulesConfig` | دالة |
| `روليس_بريديكاتيس_اسيرت_يملك_كونليديفاولتس` | `rules.predicates.assert_has_kwonlydefaults` | دالة |
| `روليس_بريديكاتيس_كونتيكست` | `rules.predicates.Context` | دالة |
| `روليس_بريديكاتيس_لوكالكونتيكست` | `rules.predicates.localcontext` | دالة |
| `روليس_بريديكاتيس_محمول` | `rules.predicates.Predicate` | دالة |
| `روليس_بريديكاتيس_محمول_2` | `rules.predicates.predicate` | دالة |
| `روليس_بريديكاتيس_محمول_تيست` | `rules.predicates.Predicate.test` | دالة |
| `روليس_بريديكاتيس_هل_جمّع_ميمبير` | `rules.predicates.is_group_member` | دالة |
| `روليس_بريديكاتيس_هل_منطقي_ليك` | `rules.predicates.is_bool_like` | دالة |
| `روليس_بيرميسيونس_أضف_بيرم` | `rules.permissions.add_perm` | دالة |
| `روليس_بيرميسيونس_احذف_بيرم` | `rules.permissions.remove_perm` | دالة |
| `روليس_بيرميسيونس_بيرم_يكسيستس` | `rules.permissions.perm_exists` | دالة |
| `روليس_بيرميسيونس_ضبط_بيرم` | `rules.permissions.set_perm` | دالة |
| `روليس_بيرميسيونس_وبجيكت_بيرميسيون_باكيند` | `rules.permissions.ObjectPermissionBackend` | دالة |
| `روليس_بيرميسيونس_وبجيكت_بيرميسيون_باكيند_اوثينتيكات` | `rules.permissions.ObjectPermissionBackend.authenticate` | دالة |
| `روليس_بيرميسيونس_وبجيكت_بيرميسيون_باكيند_يملك_بيرم` | `rules.permissions.ObjectPermissionBackend.has_perm` | دالة |
| `روليس_بيرميسيونس_وبجيكت_بيرميسيون_باكيند_يملك_مودول_بيرمس` | `rules.permissions.ObjectPermissionBackend.has_module_perms` | دالة |
| `روليس_بيرميسيونس_يملك_بيرم` | `rules.permissions.has_perm` | دالة |
| `روليس_تيمبلاتيتاجس_روليس_تيست_رول` | `rules.templatetags.rules.test_rule` | دالة |
| `روليس_تيمبلاتيتاجس_روليس_يملك_بيرم` | `rules.templatetags.rules.has_perm` | دالة |
| `روليس_روليسيتس_أضف_رول` | `rules.rulesets.add_rule` | دالة |
| `روليس_روليسيتس_احذف_رول` | `rules.rulesets.remove_rule` | دالة |
| `روليس_روليسيتس_تيست_رول` | `rules.rulesets.test_rule` | دالة |
| `روليس_روليسيتس_رول_ضبط` | `rules.rulesets.RuleSet` | دالة |
| `روليس_روليسيتس_رول_ضبط_أضف_رول` | `rules.rulesets.RuleSet.add_rule` | دالة |
| `روليس_روليسيتس_رول_ضبط_احذف_رول` | `rules.rulesets.RuleSet.remove_rule` | دالة |
| `روليس_روليسيتس_رول_ضبط_تيست_رول` | `rules.rulesets.RuleSet.test_rule` | دالة |
| `روليس_روليسيتس_رول_ضبط_رول_يكسيستس` | `rules.rulesets.RuleSet.rule_exists` | دالة |
| `روليس_روليسيتس_رول_ضبط_ضبط_رول` | `rules.rulesets.RuleSet.set_rule` | دالة |
| `روليس_روليسيتس_رول_يكسيستس` | `rules.rulesets.rule_exists` | دالة |
| `روليس_روليسيتس_ضبط_رول` | `rules.rulesets.set_rule` | دالة |
| `روليس_كونتريب_ادمين_وبجيكت_بيرميسيونس_تابولار_ينلين` | `rules.contrib.admin.ObjectPermissionsTabularInline` | دالة |
| `روليس_كونتريب_ادمين_وبجيكت_بيرميسيونس_ستاكيد_ينلين` | `rules.contrib.admin.ObjectPermissionsStackedInline` | دالة |
| `روليس_كونتريب_ادمين_وبجيكت_بيرميسيونس_موديل_ادمين` | `rules.contrib.admin.ObjectPermissionsModelAdmin` | دالة |
| `روليس_كونتريب_ادمين_وبجيكت_بيرميسيونس_موديل_ادمين_ميكسين` | `rules.contrib.admin.ObjectPermissionsModelAdminMixin` | دالة |
| `روليس_كونتريب_ادمين_وبجيكت_بيرميسيونس_موديل_ادمين_ميكسين_يملك_احذف_بيرميسيون` | `rules.contrib.admin.ObjectPermissionsModelAdminMixin.has_delete_permission` | دالة |
| `روليس_كونتريب_ادمين_وبجيكت_بيرميسيونس_موديل_ادمين_ميكسين_يملك_تشانج_بيرميسيون` | `rules.contrib.admin.ObjectPermissionsModelAdminMixin.has_change_permission` | دالة |
| `روليس_كونتريب_ادمين_وبجيكت_بيرميسيونس_موديل_ادمين_ميكسين_يملك_عرض_بيرميسيون` | `rules.contrib.admin.ObjectPermissionsModelAdminMixin.has_view_permission` | دالة |
| `روليس_كونتريب_ادمين_وبجيكت_بيرميسيونس_ينلين_موديل_ادمين_ميكسين` | `rules.contrib.admin.ObjectPermissionsInlineModelAdminMixin` | دالة |
| `روليس_كونتريب_ادمين_وبجيكت_بيرميسيونس_ينلين_موديل_ادمين_ميكسين_يملك_احذف_بيرميسيون` | `rules.contrib.admin.ObjectPermissionsInlineModelAdminMixin.has_delete_permission` | دالة |
| `روليس_كونتريب_ادمين_وبجيكت_بيرميسيونس_ينلين_موديل_ادمين_ميكسين_يملك_تشانج_بيرميسيون` | `rules.contrib.admin.ObjectPermissionsInlineModelAdminMixin.has_change_permission` | دالة |
| `روليس_كونتريب_ريست_فراميورك_اوتو_بيرميسيون_عرض_ضبط_ميكسين` | `rules.contrib.rest_framework.AutoPermissionViewSetMixin` | دالة |
| `روليس_كونتريب_ريست_فراميورك_اوتو_بيرميسيون_عرض_ضبط_ميكسين_ينيتيال` | `rules.contrib.rest_framework.AutoPermissionViewSetMixin.initial` | دالة |
