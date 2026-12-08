"""مولّد تلقائياً — مكتبة yantrix لـ APL.

مكتبة yantrix للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية yantrix، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

YANTRIX_FUNCS = {
    "يانتريكس_إعداد_جلب_إعداد": "yantrix.config.get_config",
    "يانتريكس_إعداد_كونفيجور": "yantrix.config.configure",
    "يانتريكس_شورتكوتس_إنشاء_جراف": "yantrix.shortcuts.create_graph",
    "يانتريكس_شورتكوتس_إنشاء_فلو": "yantrix.shortcuts.create_flow",
    "يانتريكس_شورتكوتس_ريكال": "yantrix.shortcuts.recall",
    "يانتريكس_شورتكوتس_ريميمبير": "yantrix.shortcuts.remember",
    "يانتريكس_شورتكوتس_شغّل": "yantrix.shortcuts.run",
    "يانتريكس_شورتكوتس_يفالوات_بوليسي": "yantrix.shortcuts.evaluate_policy",
    "يانتريكس_كلينت_بوليسي_دينيد_خطأ": "yantrix.client.PolicyDeniedError",
    "يانتريكس_كلينت_يانتريكس": "yantrix.client.Yantrix",
    "يانتريكس_كلينت_يانتريكس_إنشاء_جراف": "yantrix.client.Yantrix.create_graph",
    "يانتريكس_كلينت_يانتريكس_إنشاء_فلو": "yantrix.client.Yantrix.create_flow",
    "يانتريكس_كلينت_يانتريكس_ارون": "yantrix.client.Yantrix.arun",
    "يانتريكس_كلينت_يانتريكس_اقرأ_ميموري": "yantrix.client.Yantrix.read_memory",
    "يانتريكس_كلينت_يانتريكس_جلب_اوديت_لوجس": "yantrix.client.Yantrix.get_audit_logs",
    "يانتريكس_كلينت_يانتريكس_جلب_تراك": "yantrix.client.Yantrix.get_trace",
    "يانتريكس_كلينت_يانتريكس_جلب_سبيند": "yantrix.client.Yantrix.get_spend",
    "يانتريكس_كلينت_يانتريكس_خطأ": "yantrix.client.YantrixError",
    "يانتريكس_كلينت_يانتريكس_ريكال": "yantrix.client.Yantrix.recall",
    "يانتريكس_كلينت_يانتريكس_ريميمبير": "yantrix.client.Yantrix.remember",
    "يانتريكس_كلينت_يانتريكس_شغّل": "yantrix.client.Yantrix.run",
    "يانتريكس_كلينت_يانتريكس_شغّل_جراف": "yantrix.client.Yantrix.run_graph",
    "يانتريكس_كلينت_يانتريكس_شغّل_فلو": "yantrix.client.Yantrix.run_flow",
    "يانتريكس_كلينت_يانتريكس_ضبط_بودجيت": "yantrix.client.Yantrix.set_budget",
    "يانتريكس_كلينت_يانتريكس_فورجيت": "yantrix.client.Yantrix.forget",
    "يانتريكس_كلينت_يانتريكس_قائمة_تراسيس": "yantrix.client.Yantrix.list_traces",
    "يانتريكس_كلينت_يانتريكس_يفالوات_بوليسي": "yantrix.client.Yantrix.evaluate_policy",
}

YANTRIX_CONSTS = {
}

IMPORT_MODULES = ['yantrix', 'yantrix.client', 'yantrix.config', 'yantrix.shortcuts']
IMPORT_CHECK = r"(?<![\w.])(?:yantrix)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

YANTRIX_HELP = [
    "# yantrix - مكتبة yantrix للغة APL",
]

_YANTRIX_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _yantrix_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in YANTRIX_CONSTS:
        return YANTRIX_CONSTS[word]
    if word in YANTRIX_FUNCS:
        return YANTRIX_FUNCS[word] + (open_paren or "")
    return match.group(0)


def YANTRIX_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _YANTRIX_TOKEN.sub(_yantrix_replace, text)
