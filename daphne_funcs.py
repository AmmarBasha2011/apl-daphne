"""مولّد تلقائياً — مكتبة daphne لـ APL.

خادم ASGI لجانجو.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية daphne، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DAPHNE_FUNCS = {
    "دافني_ابس_دافن_إعداد": "daphne.apps.DaphneConfig",
    "دافني_ابس_دافن_إعداد_ريدي": "daphne.apps.DaphneConfig.ready",
    "دافني_اكسيس_اكسيس_سجل_جينيراتور": "daphne.access.AccessLogGenerator",
    "دافني_اكسيس_اكسيس_سجل_جينيراتور_اكتب_ينتري": "daphne.access.AccessLogGenerator.write_entry",
    "دافني_تشيكس_تشيك_دافن_ينستاليد": "daphne.checks.check_daphne_installed",
    "دافني_سيرفير_سيرفير": "daphne.server.Server",
    "دافني_سيرفير_سيرفير_إنشاء_ابليكاتيون": "daphne.server.Server.create_application",
    "دافني_سيرفير_سيرفير_إيقاف": "daphne.server.Server.stop",
    "دافني_سيرفير_سيرفير_ابليكاتيون_تشيكير": "daphne.server.Server.application_checker",
    "دافني_سيرفير_سيرفير_بروتوكول_ديسكونيكتيد": "daphne.server.Server.protocol_disconnected",
    "دافني_سيرفير_سيرفير_بروتوكول_كونيكتيد": "daphne.server.Server.protocol_connected",
    "دافني_سيرفير_سيرفير_تشيك_هيديرس_نوع": "daphne.server.Server.check_headers_type",
    "دافني_سيرفير_سيرفير_سجل_اكتيون": "daphne.server.Server.log_action",
    "دافني_سيرفير_سيرفير_شغّل": "daphne.server.Server.run",
    "دافني_سيرفير_سيرفير_كيل_كل_ابليكاتيونس": "daphne.server.Server.kill_all_applications",
    "دافني_سيرفير_سيرفير_ليستين_خطأ": "daphne.server.Server.listen_error",
    "دافني_سيرفير_سيرفير_ليستين_سوكسيس": "daphne.server.Server.listen_success",
    "دافني_سيرفير_سيرفير_مهلة_تشيكير": "daphne.server.Server.timeout_checker",
    "دافني_سيرفير_سيرفير_هاندل_ريبلي": "daphne.server.Server.handle_reply",
    "دافني_كلي_كوماند_سطر_ينتيرفاك": "daphne.cli.CommandLineInterface",
    "دافني_كلي_كوماند_سطر_ينتيرفاك_حمّل_اسجي_اب": "daphne.cli.CommandLineInterface.load_asgi_app",
    "دافني_كلي_كوماند_سطر_ينتيرفاك_شغّل": "daphne.cli.CommandLineInterface.run",
    "دافني_كلي_كوماند_سطر_ينتيرفاك_ينتريبوينت": "daphne.cli.CommandLineInterface.entrypoint",
    "دافني_ماناجيمينت_كوماندس_رونسيرفير_جلب_افتراضي_ابليكاتيون": "daphne.management.commands.runserver.get_default_application",
    "دافني_ماناجيمينت_كوماندس_رونسيرفير_كوماند": "daphne.management.commands.runserver.Command",
    "دافني_ماناجيمينت_كوماندس_رونسيرفير_كوماند_أضف_ارجومينتس": "daphne.management.commands.runserver.Command.add_arguments",
    "دافني_ماناجيمينت_كوماندس_رونسيرفير_كوماند_جلب_ابليكاتيون": "daphne.management.commands.runserver.Command.get_application",
    "دافني_ماناجيمينت_كوماندس_رونسيرفير_كوماند_سجل_اكتيون": "daphne.management.commands.runserver.Command.log_action",
    "دافني_ماناجيمينت_كوماندس_رونسيرفير_كوماند_هاندل": "daphne.management.commands.runserver.Command.handle",
    "دافني_ماناجيمينت_كوماندس_رونسيرفير_كوماند_ينير_شغّل": "daphne.management.commands.runserver.Command.inner_run",
    "دافني_هتب_بروتوكول_HTTP_فاكتوري": "daphne.http_protocol.HTTPFactory",
    "دافني_هتب_بروتوكول_HTTP_فاكتوري_اكسيبتابل_بروتوكولس": "daphne.http_protocol.HTTPFactory.acceptableProtocols",
    "دافني_هتب_بروتوكول_HTTP_فاكتوري_بويلد_بروتوكول": "daphne.http_protocol.HTTPFactory.buildProtocol",
    "دافني_هتب_بروتوكول_ويب_ريكويست": "daphne.http_protocol.WebRequest",
    "دافني_هتب_بروتوكول_ويب_ريكويست_باسيك_خطأ": "daphne.http_protocol.WebRequest.basic_error",
    "دافني_هتب_بروتوكول_ويب_ريكويست_بروسيس": "daphne.http_protocol.WebRequest.process",
    "دافني_هتب_بروتوكول_ويب_ريكويست_تشيك_تيمياوتس": "daphne.http_protocol.WebRequest.check_timeouts",
    "دافني_هتب_بروتوكول_ويب_ريكويست_دوراتيون": "daphne.http_protocol.WebRequest.duration",
    "دافني_هتب_بروتوكول_ويب_ريكويست_سيند_ديسكونيكت": "daphne.http_protocol.WebRequest.send_disconnect",
    "دافني_هتب_بروتوكول_ويب_ريكويست_فينيش": "daphne.http_protocol.WebRequest.finish",
    "دافني_هتب_بروتوكول_ويب_ريكويست_كونيكتيون_لوست": "daphne.http_protocol.WebRequest.connectionLost",
    "دافني_هتب_بروتوكول_ويب_ريكويست_هاندل_استثناء": "daphne.http_protocol.WebRequest.handle_exception",
    "دافني_هتب_بروتوكول_ويب_ريكويست_هاندل_ريبلي": "daphne.http_protocol.WebRequest.handle_reply",
    "دافني_وتيلس_بارس_كس_فوروارديد_فور": "daphne.utils.parse_x_forwarded_for",
    "دافني_وتيلس_هيدير_قيمة": "daphne.utils.header_value",
    "دافني_وتيلس_يمبورت_حسب_مسار": "daphne.utils.import_by_path",
    "دافني_وس_بروتوكول_ويب_سوكيت_بروتوكول": "daphne.ws_protocol.WebSocketProtocol",
    "دافني_وس_بروتوكول_ويب_سوكيت_بروتوكول_ابليكاتيون_إنشاء_فيليد": "daphne.ws_protocol.WebSocketProtocol.applicationCreateFailed",
    "دافني_وس_بروتوكول_ويب_سوكيت_بروتوكول_ابليكاتيون_إنشاء_وركيد": "daphne.ws_protocol.WebSocketProtocol.applicationCreateWorked",
    "دافني_وس_بروتوكول_ويب_سوكيت_بروتوكول_تشيك_تيمياوتس": "daphne.ws_protocol.WebSocketProtocol.check_timeouts",
    "دافني_وس_بروتوكول_ويب_سوكيت_بروتوكول_دوراتيون": "daphne.ws_protocol.WebSocketProtocol.duration",
    "دافني_وس_بروتوكول_ويب_سوكيت_بروتوكول_سيرفير_أغلق": "daphne.ws_protocol.WebSocketProtocol.serverClose",
    "دافني_وس_بروتوكول_ويب_سوكيت_بروتوكول_سيرفير_اكسيبت": "daphne.ws_protocol.WebSocketProtocol.serverAccept",
    "دافني_وس_بروتوكول_ويب_سوكيت_بروتوكول_سيرفير_ريجيكت": "daphne.ws_protocol.WebSocketProtocol.serverReject",
    "دافني_وس_بروتوكول_ويب_سوكيت_بروتوكول_سيرفير_سيند": "daphne.ws_protocol.WebSocketProtocol.serverSend",
    "دافني_وس_بروتوكول_ويب_سوكيت_بروتوكول_عند_أغلق": "daphne.ws_protocol.WebSocketProtocol.onClose",
    "دافني_وس_بروتوكول_ويب_سوكيت_بروتوكول_عند_افتح": "daphne.ws_protocol.WebSocketProtocol.onOpen",
    "دافني_وس_بروتوكول_ويب_سوكيت_بروتوكول_عند_كونيكت": "daphne.ws_protocol.WebSocketProtocol.onConnect",
    "دافني_وس_بروتوكول_ويب_سوكيت_بروتوكول_عند_ميساج": "daphne.ws_protocol.WebSocketProtocol.onMessage",
    "دافني_وس_بروتوكول_ويب_سوكيت_بروتوكول_هاندل_استثناء": "daphne.ws_protocol.WebSocketProtocol.handle_exception",
    "دافني_وس_بروتوكول_ويب_سوكيت_بروتوكول_هاندل_ريبلي": "daphne.ws_protocol.WebSocketProtocol.handle_reply",
    "دافني_وس_بروتوكول_ويب_سوكيت_فاكتوري": "daphne.ws_protocol.WebSocketFactory",
    "دافني_وس_بروتوكول_ويب_سوكيت_فاكتوري_بويلد_بروتوكول": "daphne.ws_protocol.WebSocketFactory.buildProtocol",
    "دافني_يندبوينتس_بويلد_يندبوينت_ديسكريبتيون_سترينجس": "daphne.endpoints.build_endpoint_description_strings",
}

DAPHNE_CONSTS = {
    "دافني_PY38_WIN": "daphne.PY38_WIN",
    "دافني_كلي_افتراضي_HOST": "daphne.cli.DEFAULT_HOST",
    "دافني_كلي_افتراضي_PORT": "daphne.cli.DEFAULT_PORT",
}

IMPORT_MODULES = ['daphne', 'daphne.access', 'daphne.apps', 'daphne.checks', 'daphne.cli', 'daphne.endpoints', 'daphne.http_protocol', 'daphne.management.commands.runserver', 'daphne.server', 'daphne.utils', 'daphne.ws_protocol']
IMPORT_CHECK = r"(?<![\w.])(?:daphne)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DAPHNE_HELP = [
    "# daphne - خادم ASGI لجانجو",
]

_DAPHNE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _daphne_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DAPHNE_CONSTS:
        return DAPHNE_CONSTS[word]
    if word in DAPHNE_FUNCS:
        return DAPHNE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DAPHNE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DAPHNE_TOKEN.sub(_daphne_replace, text)
