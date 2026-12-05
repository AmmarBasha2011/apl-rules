"""مولّد تلقائياً — مكتبة rules لـ APL.

مكتبة rules للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية rules، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

RULES_FUNCS = {
    "روليس_ابس_اوتوديسكوفير_روليس_إعداد": "rules.apps.AutodiscoverRulesConfig",
    "روليس_ابس_اوتوديسكوفير_روليس_إعداد_ريدي": "rules.apps.AutodiscoverRulesConfig.ready",
    "روليس_ابس_روليس_إعداد": "rules.apps.RulesConfig",
    "روليس_بريديكاتيس_اسيرت_يملك_كونليديفاولتس": "rules.predicates.assert_has_kwonlydefaults",
    "روليس_بريديكاتيس_كونتيكست": "rules.predicates.Context",
    "روليس_بريديكاتيس_لوكالكونتيكست": "rules.predicates.localcontext",
    "روليس_بريديكاتيس_محمول": "rules.predicates.Predicate",
    "روليس_بريديكاتيس_محمول_2": "rules.predicates.predicate",
    "روليس_بريديكاتيس_محمول_تيست": "rules.predicates.Predicate.test",
    "روليس_بريديكاتيس_هل_جمّع_ميمبير": "rules.predicates.is_group_member",
    "روليس_بريديكاتيس_هل_منطقي_ليك": "rules.predicates.is_bool_like",
    "روليس_بيرميسيونس_أضف_بيرم": "rules.permissions.add_perm",
    "روليس_بيرميسيونس_احذف_بيرم": "rules.permissions.remove_perm",
    "روليس_بيرميسيونس_بيرم_يكسيستس": "rules.permissions.perm_exists",
    "روليس_بيرميسيونس_ضبط_بيرم": "rules.permissions.set_perm",
    "روليس_بيرميسيونس_وبجيكت_بيرميسيون_باكيند": "rules.permissions.ObjectPermissionBackend",
    "روليس_بيرميسيونس_وبجيكت_بيرميسيون_باكيند_اوثينتيكات": "rules.permissions.ObjectPermissionBackend.authenticate",
    "روليس_بيرميسيونس_وبجيكت_بيرميسيون_باكيند_يملك_بيرم": "rules.permissions.ObjectPermissionBackend.has_perm",
    "روليس_بيرميسيونس_وبجيكت_بيرميسيون_باكيند_يملك_مودول_بيرمس": "rules.permissions.ObjectPermissionBackend.has_module_perms",
    "روليس_بيرميسيونس_يملك_بيرم": "rules.permissions.has_perm",
    "روليس_تيمبلاتيتاجس_روليس_تيست_رول": "rules.templatetags.rules.test_rule",
    "روليس_تيمبلاتيتاجس_روليس_يملك_بيرم": "rules.templatetags.rules.has_perm",
    "روليس_روليسيتس_أضف_رول": "rules.rulesets.add_rule",
    "روليس_روليسيتس_احذف_رول": "rules.rulesets.remove_rule",
    "روليس_روليسيتس_تيست_رول": "rules.rulesets.test_rule",
    "روليس_روليسيتس_رول_ضبط": "rules.rulesets.RuleSet",
    "روليس_روليسيتس_رول_ضبط_أضف_رول": "rules.rulesets.RuleSet.add_rule",
    "روليس_روليسيتس_رول_ضبط_احذف_رول": "rules.rulesets.RuleSet.remove_rule",
    "روليس_روليسيتس_رول_ضبط_تيست_رول": "rules.rulesets.RuleSet.test_rule",
    "روليس_روليسيتس_رول_ضبط_رول_يكسيستس": "rules.rulesets.RuleSet.rule_exists",
    "روليس_روليسيتس_رول_ضبط_ضبط_رول": "rules.rulesets.RuleSet.set_rule",
    "روليس_روليسيتس_رول_يكسيستس": "rules.rulesets.rule_exists",
    "روليس_روليسيتس_ضبط_رول": "rules.rulesets.set_rule",
    "روليس_كونتريب_ادمين_وبجيكت_بيرميسيونس_تابولار_ينلين": "rules.contrib.admin.ObjectPermissionsTabularInline",
    "روليس_كونتريب_ادمين_وبجيكت_بيرميسيونس_ستاكيد_ينلين": "rules.contrib.admin.ObjectPermissionsStackedInline",
    "روليس_كونتريب_ادمين_وبجيكت_بيرميسيونس_موديل_ادمين": "rules.contrib.admin.ObjectPermissionsModelAdmin",
    "روليس_كونتريب_ادمين_وبجيكت_بيرميسيونس_موديل_ادمين_ميكسين": "rules.contrib.admin.ObjectPermissionsModelAdminMixin",
    "روليس_كونتريب_ادمين_وبجيكت_بيرميسيونس_موديل_ادمين_ميكسين_يملك_احذف_بيرميسيون": "rules.contrib.admin.ObjectPermissionsModelAdminMixin.has_delete_permission",
    "روليس_كونتريب_ادمين_وبجيكت_بيرميسيونس_موديل_ادمين_ميكسين_يملك_تشانج_بيرميسيون": "rules.contrib.admin.ObjectPermissionsModelAdminMixin.has_change_permission",
    "روليس_كونتريب_ادمين_وبجيكت_بيرميسيونس_موديل_ادمين_ميكسين_يملك_عرض_بيرميسيون": "rules.contrib.admin.ObjectPermissionsModelAdminMixin.has_view_permission",
    "روليس_كونتريب_ادمين_وبجيكت_بيرميسيونس_ينلين_موديل_ادمين_ميكسين": "rules.contrib.admin.ObjectPermissionsInlineModelAdminMixin",
    "روليس_كونتريب_ادمين_وبجيكت_بيرميسيونس_ينلين_موديل_ادمين_ميكسين_يملك_احذف_بيرميسيون": "rules.contrib.admin.ObjectPermissionsInlineModelAdminMixin.has_delete_permission",
    "روليس_كونتريب_ادمين_وبجيكت_بيرميسيونس_ينلين_موديل_ادمين_ميكسين_يملك_تشانج_بيرميسيون": "rules.contrib.admin.ObjectPermissionsInlineModelAdminMixin.has_change_permission",
    "روليس_كونتريب_ريست_فراميورك_اوتو_بيرميسيون_عرض_ضبط_ميكسين": "rules.contrib.rest_framework.AutoPermissionViewSetMixin",
    "روليس_كونتريب_ريست_فراميورك_اوتو_بيرميسيون_عرض_ضبط_ميكسين_ينيتيال": "rules.contrib.rest_framework.AutoPermissionViewSetMixin.initial",
}

RULES_CONSTS = {
}

IMPORT_MODULES = ['rules', 'rules.apps', 'rules.contrib.admin', 'rules.contrib.rest_framework', 'rules.permissions', 'rules.predicates', 'rules.rulesets', 'rules.templatetags.rules']
IMPORT_CHECK = r"(?<![\w.])(?:rules)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

RULES_HELP = [
    "# rules - مكتبة rules للغة APL",
]

_RULES_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _rules_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in RULES_CONSTS:
        return RULES_CONSTS[word]
    if word in RULES_FUNCS:
        return RULES_FUNCS[word] + (open_paren or "")
    return match.group(0)


def RULES_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _RULES_TOKEN.sub(_rules_replace, text)
