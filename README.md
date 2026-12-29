Last updated: 2026-12-02

# مكتبة daphne للغة APL

خادم ASGI لجانجو. كلمات عربية للغة APL تلف حزمة Python الحقيقية `daphne`.

## التثبيت

```
عمار مكتبة تحميل daphne
```

أو من داخل مشروعك:

```apl
استورد daphne
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `daphne`، فلازم تكون متسطبة:

```
pip install daphne
```

## الكلمات اللي بتضيفها

**67 عنصراً عربياً** (الدوال: 64، الثوابت: 3).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `دافني_ابس_دافن_إعداد` | `daphne.apps.DaphneConfig` | دالة |
| `دافني_ابس_دافن_إعداد_ريدي` | `daphne.apps.DaphneConfig.ready` | دالة |
| `دافني_اكسيس_اكسيس_سجل_جينيراتور` | `daphne.access.AccessLogGenerator` | دالة |
| `دافني_اكسيس_اكسيس_سجل_جينيراتور_اكتب_ينتري` | `daphne.access.AccessLogGenerator.write_entry` | دالة |
| `دافني_تشيكس_تشيك_دافن_ينستاليد` | `daphne.checks.check_daphne_installed` | دالة |
| `دافني_سيرفير_سيرفير` | `daphne.server.Server` | دالة |
| `دافني_سيرفير_سيرفير_إنشاء_ابليكاتيون` | `daphne.server.Server.create_application` | دالة |
| `دافني_سيرفير_سيرفير_إيقاف` | `daphne.server.Server.stop` | دالة |
| `دافني_سيرفير_سيرفير_ابليكاتيون_تشيكير` | `daphne.server.Server.application_checker` | دالة |
| `دافني_سيرفير_سيرفير_بروتوكول_ديسكونيكتيد` | `daphne.server.Server.protocol_disconnected` | دالة |
| `دافني_سيرفير_سيرفير_بروتوكول_كونيكتيد` | `daphne.server.Server.protocol_connected` | دالة |
| `دافني_سيرفير_سيرفير_تشيك_هيديرس_نوع` | `daphne.server.Server.check_headers_type` | دالة |
| `دافني_سيرفير_سيرفير_سجل_اكتيون` | `daphne.server.Server.log_action` | دالة |
| `دافني_سيرفير_سيرفير_شغّل` | `daphne.server.Server.run` | دالة |
| `دافني_سيرفير_سيرفير_كيل_كل_ابليكاتيونس` | `daphne.server.Server.kill_all_applications` | دالة |
| `دافني_سيرفير_سيرفير_ليستين_خطأ` | `daphne.server.Server.listen_error` | دالة |
| `دافني_سيرفير_سيرفير_ليستين_سوكسيس` | `daphne.server.Server.listen_success` | دالة |
| `دافني_سيرفير_سيرفير_مهلة_تشيكير` | `daphne.server.Server.timeout_checker` | دالة |
| `دافني_سيرفير_سيرفير_هاندل_ريبلي` | `daphne.server.Server.handle_reply` | دالة |
| `دافني_كلي_كوماند_سطر_ينتيرفاك` | `daphne.cli.CommandLineInterface` | دالة |
| `دافني_كلي_كوماند_سطر_ينتيرفاك_حمّل_اسجي_اب` | `daphne.cli.CommandLineInterface.load_asgi_app` | دالة |
| `دافني_كلي_كوماند_سطر_ينتيرفاك_شغّل` | `daphne.cli.CommandLineInterface.run` | دالة |
| `دافني_كلي_كوماند_سطر_ينتيرفاك_ينتريبوينت` | `daphne.cli.CommandLineInterface.entrypoint` | دالة |
| `دافني_ماناجيمينت_كوماندس_رونسيرفير_جلب_افتراضي_ابليكاتيون` | `daphne.management.commands.runserver.get_default_application` | دالة |
| `دافني_ماناجيمينت_كوماندس_رونسيرفير_كوماند` | `daphne.management.commands.runserver.Command` | دالة |
| `دافني_ماناجيمينت_كوماندس_رونسيرفير_كوماند_أضف_ارجومينتس` | `daphne.management.commands.runserver.Command.add_arguments` | دالة |
| `دافني_ماناجيمينت_كوماندس_رونسيرفير_كوماند_جلب_ابليكاتيون` | `daphne.management.commands.runserver.Command.get_application` | دالة |
| `دافني_ماناجيمينت_كوماندس_رونسيرفير_كوماند_سجل_اكتيون` | `daphne.management.commands.runserver.Command.log_action` | دالة |
| `دافني_ماناجيمينت_كوماندس_رونسيرفير_كوماند_هاندل` | `daphne.management.commands.runserver.Command.handle` | دالة |
| `دافني_ماناجيمينت_كوماندس_رونسيرفير_كوماند_ينير_شغّل` | `daphne.management.commands.runserver.Command.inner_run` | دالة |
| `دافني_هتب_بروتوكول_HTTP_فاكتوري` | `daphne.http_protocol.HTTPFactory` | دالة |
| `دافني_هتب_بروتوكول_HTTP_فاكتوري_اكسيبتابل_بروتوكولس` | `daphne.http_protocol.HTTPFactory.acceptableProtocols` | دالة |
| `دافني_هتب_بروتوكول_HTTP_فاكتوري_بويلد_بروتوكول` | `daphne.http_protocol.HTTPFactory.buildProtocol` | دالة |
| `دافني_هتب_بروتوكول_ويب_ريكويست` | `daphne.http_protocol.WebRequest` | دالة |
| `دافني_هتب_بروتوكول_ويب_ريكويست_باسيك_خطأ` | `daphne.http_protocol.WebRequest.basic_error` | دالة |
| `دافني_هتب_بروتوكول_ويب_ريكويست_بروسيس` | `daphne.http_protocol.WebRequest.process` | دالة |
| `دافني_هتب_بروتوكول_ويب_ريكويست_تشيك_تيمياوتس` | `daphne.http_protocol.WebRequest.check_timeouts` | دالة |
| `دافني_هتب_بروتوكول_ويب_ريكويست_دوراتيون` | `daphne.http_protocol.WebRequest.duration` | دالة |
| `دافني_هتب_بروتوكول_ويب_ريكويست_سيند_ديسكونيكت` | `daphne.http_protocol.WebRequest.send_disconnect` | دالة |
| `دافني_هتب_بروتوكول_ويب_ريكويست_فينيش` | `daphne.http_protocol.WebRequest.finish` | دالة |
| `دافني_هتب_بروتوكول_ويب_ريكويست_كونيكتيون_لوست` | `daphne.http_protocol.WebRequest.connectionLost` | دالة |
| `دافني_هتب_بروتوكول_ويب_ريكويست_هاندل_استثناء` | `daphne.http_protocol.WebRequest.handle_exception` | دالة |
| `دافني_هتب_بروتوكول_ويب_ريكويست_هاندل_ريبلي` | `daphne.http_protocol.WebRequest.handle_reply` | دالة |
| `دافني_وتيلس_بارس_كس_فوروارديد_فور` | `daphne.utils.parse_x_forwarded_for` | دالة |
| `دافني_وتيلس_هيدير_قيمة` | `daphne.utils.header_value` | دالة |
| `دافني_وتيلس_يمبورت_حسب_مسار` | `daphne.utils.import_by_path` | دالة |
| `دافني_وس_بروتوكول_ويب_سوكيت_بروتوكول` | `daphne.ws_protocol.WebSocketProtocol` | دالة |
| `دافني_وس_بروتوكول_ويب_سوكيت_بروتوكول_ابليكاتيون_إنشاء_فيليد` | `daphne.ws_protocol.WebSocketProtocol.applicationCreateFailed` | دالة |
| `دافني_وس_بروتوكول_ويب_سوكيت_بروتوكول_ابليكاتيون_إنشاء_وركيد` | `daphne.ws_protocol.WebSocketProtocol.applicationCreateWorked` | دالة |
| `دافني_وس_بروتوكول_ويب_سوكيت_بروتوكول_تشيك_تيمياوتس` | `daphne.ws_protocol.WebSocketProtocol.check_timeouts` | دالة |
| `دافني_وس_بروتوكول_ويب_سوكيت_بروتوكول_دوراتيون` | `daphne.ws_protocol.WebSocketProtocol.duration` | دالة |
| `دافني_وس_بروتوكول_ويب_سوكيت_بروتوكول_سيرفير_أغلق` | `daphne.ws_protocol.WebSocketProtocol.serverClose` | دالة |
| `دافني_وس_بروتوكول_ويب_سوكيت_بروتوكول_سيرفير_اكسيبت` | `daphne.ws_protocol.WebSocketProtocol.serverAccept` | دالة |
| `دافني_وس_بروتوكول_ويب_سوكيت_بروتوكول_سيرفير_ريجيكت` | `daphne.ws_protocol.WebSocketProtocol.serverReject` | دالة |
| `دافني_وس_بروتوكول_ويب_سوكيت_بروتوكول_سيرفير_سيند` | `daphne.ws_protocol.WebSocketProtocol.serverSend` | دالة |
| `دافني_وس_بروتوكول_ويب_سوكيت_بروتوكول_عند_أغلق` | `daphne.ws_protocol.WebSocketProtocol.onClose` | دالة |
| `دافني_وس_بروتوكول_ويب_سوكيت_بروتوكول_عند_افتح` | `daphne.ws_protocol.WebSocketProtocol.onOpen` | دالة |
| `دافني_وس_بروتوكول_ويب_سوكيت_بروتوكول_عند_كونيكت` | `daphne.ws_protocol.WebSocketProtocol.onConnect` | دالة |
| `دافني_وس_بروتوكول_ويب_سوكيت_بروتوكول_عند_ميساج` | `daphne.ws_protocol.WebSocketProtocol.onMessage` | دالة |
| `دافني_وس_بروتوكول_ويب_سوكيت_بروتوكول_هاندل_استثناء` | `daphne.ws_protocol.WebSocketProtocol.handle_exception` | دالة |
| `دافني_وس_بروتوكول_ويب_سوكيت_بروتوكول_هاندل_ريبلي` | `daphne.ws_protocol.WebSocketProtocol.handle_reply` | دالة |
| `دافني_وس_بروتوكول_ويب_سوكيت_فاكتوري` | `daphne.ws_protocol.WebSocketFactory` | دالة |
| `دافني_وس_بروتوكول_ويب_سوكيت_فاكتوري_بويلد_بروتوكول` | `daphne.ws_protocol.WebSocketFactory.buildProtocol` | دالة |
| `دافني_يندبوينتس_بويلد_يندبوينت_ديسكريبتيون_سترينجس` | `daphne.endpoints.build_endpoint_description_strings` | دالة |
| `دافني_PY38_WIN` | `daphne.PY38_WIN` | ثابت |
| `دافني_كلي_افتراضي_HOST` | `daphne.cli.DEFAULT_HOST` | ثابت |
| `دافني_كلي_افتراضي_PORT` | `daphne.cli.DEFAULT_PORT` | ثابت |
