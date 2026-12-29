Last updated: 2026-12-07

# مكتبة ifctester للغة APL

مكتبة ifctester للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `ifctester`.

## التثبيت

```
عمار مكتبة تحميل ifctester
```

أو من داخل مشروعك:

```apl
استورد ifctester
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `ifctester`، فلازم تكون متسطبة:

```
pip install ifctester
```

## الكلمات اللي بتضيفها

**126 عنصراً عربياً** (الدوال: 121، الثوابت: 5).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `يفكتيستير_ريبورتير_بكف` | `ifctester.reporter.Bcf` | دالة |
| `يفكتيستير_ريبورتير_بكف_إلى_ملف` | `ifctester.reporter.Bcf.to_file` | دالة |
| `يفكتيستير_ريبورتير_بكف_ريبورت_فيليد_ينتيتيس` | `ifctester.reporter.Bcf.report_failed_entities` | دالة |
| `يفكتيستير_ريبورتير_تكست` | `ifctester.reporter.Txt` | دالة |
| `يفكتيستير_ريبورتير_تكست_إلى_ملف` | `ifctester.reporter.Txt.to_file` | دالة |
| `يفكتيستير_ريبورتير_تكست_إلى_نص` | `ifctester.reporter.Txt.to_string` | دالة |
| `يفكتيستير_ريبورتير_تكست_برينت` | `ifctester.reporter.Txt.print` | دالة |
| `يفكتيستير_ريبورتير_جسون` | `ifctester.reporter.Json` | دالة |
| `يفكتيستير_ريبورتير_جسون_إلى_ملف` | `ifctester.reporter.Json.to_file` | دالة |
| `يفكتيستير_ريبورتير_جسون_إلى_نص` | `ifctester.reporter.Json.to_string` | دالة |
| `يفكتيستير_ريبورتير_جسون_ريبورت` | `ifctester.reporter.Json.report` | دالة |
| `يفكتيستير_ريبورتير_جسون_ريبورت_ابليكابل_ينتيتيس` | `ifctester.reporter.Json.report_applicable_entities` | دالة |
| `يفكتيستير_ريبورتير_جسون_ريبورت_باسيد_ينتيتيس` | `ifctester.reporter.Json.report_passed_entities` | دالة |
| `يفكتيستير_ريبورتير_جسون_ريبورت_سبيسيفيكاتيون` | `ifctester.reporter.Json.report_specification` | دالة |
| `يفكتيستير_ريبورتير_جسون_ريبورت_فيليد_ينتيتيس` | `ifctester.reporter.Json.report_failed_entities` | دالة |
| `يفكتيستير_ريبورتير_جسون_ينكود` | `ifctester.reporter.Json.encode` | دالة |
| `يفكتيستير_ريبورتير_جلب_ريكويريمينت_لابيل_قيمة` | `ifctester.reporter.get_requirement_label_value` | دالة |
| `يفكتيستير_ريبورتير_جلب_كارديناليتي` | `ifctester.reporter.get_cardinality` | دالة |
| `يفكتيستير_ريبورتير_ريبورتير` | `ifctester.reporter.Reporter` | دالة |
| `يفكتيستير_ريبورتير_ريبورتير_إلى_نص` | `ifctester.reporter.Reporter.to_string` | دالة |
| `يفكتيستير_ريبورتير_ريبورتير_اكتب` | `ifctester.reporter.Reporter.write` | دالة |
| `يفكتيستير_ريبورتير_ريبورتير_ريبورت` | `ifctester.reporter.Reporter.report` | دالة |
| `يفكتيستير_ريبورتير_ريسولتس` | `ifctester.reporter.Results` | دالة |
| `يفكتيستير_ريبورتير_ريسولتس_ريكويريمينت` | `ifctester.reporter.ResultsRequirement` | دالة |
| `يفكتيستير_ريبورتير_ريسولتس_سبيسيفيكاتيون` | `ifctester.reporter.ResultsSpecification` | دالة |
| `يفكتيستير_ريبورتير_ريسولتس_ينتيتي` | `ifctester.reporter.ResultsEntity` | دالة |
| `يفكتيستير_ريبورتير_سقليت` | `ifctester.reporter.Sqlite` | دالة |
| `يفكتيستير_ريبورتير_سقليت_إلى_ملف` | `ifctester.reporter.Sqlite.to_file` | دالة |
| `يفكتيستير_ريبورتير_سقليت_إلى_نص` | `ifctester.reporter.Sqlite.to_string` | دالة |
| `يفكتيستير_ريبورتير_سقليت_اكتب_ريكويريمينت` | `ifctester.reporter.Sqlite.write_requirement` | دالة |
| `يفكتيستير_ريبورتير_سقليت_اكتب_سبيسيفيكاتيون` | `ifctester.reporter.Sqlite.write_specification` | دالة |
| `يفكتيستير_ريبورتير_سقليت_اكتب_ميتا` | `ifctester.reporter.Sqlite.write_meta` | دالة |
| `يفكتيستير_ريبورتير_سقليت_تكرار_ينتيتي_روس` | `ifctester.reporter.Sqlite.iter_entity_rows` | دالة |
| `يفكتيستير_ريبورتير_سقليت_جلب_ريسون_يد` | `ifctester.reporter.Sqlite.get_reason_id` | دالة |
| `يفكتيستير_ريبورتير_سقليت_جلب_ينتيتي_رو` | `ifctester.reporter.Sqlite.get_entity_row` | دالة |
| `يفكتيستير_ريبورتير_سقليت_ريبورت` | `ifctester.reporter.Sqlite.report` | دالة |
| `يفكتيستير_ريبورتير_كونسول` | `ifctester.reporter.Console` | دالة |
| `يفكتيستير_ريبورتير_كونسول_برينت` | `ifctester.reporter.Console.print` | دالة |
| `يفكتيستير_ريبورتير_كونسول_ريبورت` | `ifctester.reporter.Console.report` | دالة |
| `يفكتيستير_ريبورتير_كونسول_ريبورت_ريسون` | `ifctester.reporter.Console.report_reason` | دالة |
| `يفكتيستير_ريبورتير_كونسول_ريبورت_سبيسيفيكاتيون` | `ifctester.reporter.Console.report_specification` | دالة |
| `يفكتيستير_ريبورتير_كونسول_ضبط_ستيل` | `ifctester.reporter.Console.set_style` | دالة |
| `يفكتيستير_ريبورتير_هتمل` | `ifctester.reporter.Html` | دالة |
| `يفكتيستير_ريبورتير_هتمل_إلى_ملف` | `ifctester.reporter.Html.to_file` | دالة |
| `يفكتيستير_ريبورتير_هتمل_إلى_نص` | `ifctester.reporter.Html.to_string` | دالة |
| `يفكتيستير_ريبورتير_هتمل_جمّع_حسب_نوع` | `ifctester.reporter.Html.group_by_type` | دالة |
| `يفكتيستير_ريبورتير_هتمل_حد_ينتيتيس` | `ifctester.reporter.Html.limit_entities` | دالة |
| `يفكتيستير_ريبورتير_هتمل_ريبورت` | `ifctester.reporter.Html.report` | دالة |
| `يفكتيستير_ريبورتير_ودس` | `ifctester.reporter.Ods` | دالة |
| `يفكتيستير_ريبورتير_ودس_إلى_ملف` | `ifctester.reporter.Ods.to_file` | دالة |
| `يفكتيستير_ريبورتير_ودس_سوماري` | `ifctester.reporter.OdsSummary` | دالة |
| `يفكتيستير_ريبورتير_ودس_سوماري_إلى_ملف` | `ifctester.reporter.OdsSummary.to_file` | دالة |
| `يفكتيستير_ريبورتير_ودس_سوماري_يكسيل_ساف_سبريدشيت_اسم` | `ifctester.reporter.OdsSummary.excel_safe_spreadsheet_name` | دالة |
| `يفكتيستير_ريبورتير_ودس_يكسيل_ساف_سبريدشيت_اسم` | `ifctester.reporter.Ods.excel_safe_spreadsheet_name` | دالة |
| `يفكتيستير_فاسيت_اتريبوت` | `ifctester.facet.Attribute` | دالة |
| `يفكتيستير_فاسيت_اتريبوت_صفّي` | `ifctester.facet.Attribute.filter` | دالة |
| `يفكتيستير_فاسيت_اتريبوت_نتيجة` | `ifctester.facet.AttributeResult` | دالة |
| `يفكتيستير_فاسيت_اتريبوت_نتيجة_إلى_نص` | `ifctester.facet.AttributeResult.to_string` | دالة |
| `يفكتيستير_فاسيت_بروبيرتي` | `ifctester.facet.Property` | دالة |
| `يفكتيستير_فاسيت_بروبيرتي_جلب_بروبيرتيس` | `ifctester.facet.Property.get_properties` | دالة |
| `يفكتيستير_فاسيت_بروبيرتي_صفّي` | `ifctester.facet.Property.filter` | دالة |
| `يفكتيستير_فاسيت_بروبيرتي_نتيجة` | `ifctester.facet.PropertyResult` | دالة |
| `يفكتيستير_فاسيت_بروبيرتي_نتيجة_إلى_نص` | `ifctester.facet.PropertyResult.to_string` | دالة |
| `يفكتيستير_فاسيت_جزء_من` | `ifctester.facet.PartOf` | دالة |
| `يفكتيستير_فاسيت_جزء_من_اسديكت` | `ifctester.facet.PartOf.asdict` | دالة |
| `يفكتيستير_فاسيت_جزء_من_بارس` | `ifctester.facet.PartOf.parse` | دالة |
| `يفكتيستير_فاسيت_جزء_من_جلب_بارينت` | `ifctester.facet.PartOf.get_parent` | دالة |
| `يفكتيستير_فاسيت_جزء_من_صفّي` | `ifctester.facet.PartOf.filter` | دالة |
| `يفكتيستير_فاسيت_جزء_من_نتيجة` | `ifctester.facet.PartOfResult` | دالة |
| `يفكتيستير_فاسيت_جزء_من_نتيجة_إلى_نص` | `ifctester.facet.PartOfResult.to_string` | دالة |
| `يفكتيستير_فاسيت_ريستريكتيون` | `ifctester.facet.Restriction` | دالة |
| `يفكتيستير_فاسيت_ريستريكتيون_اسديكت` | `ifctester.facet.Restriction.asdict` | دالة |
| `يفكتيستير_فاسيت_ريستريكتيون_بارس` | `ifctester.facet.Restriction.parse` | دالة |
| `يفكتيستير_فاسيت_فاسيت` | `ifctester.facet.Facet` | دالة |
| `يفكتيستير_فاسيت_فاسيت_إلى_نص` | `ifctester.facet.Facet.to_string` | دالة |
| `يفكتيستير_فاسيت_فاسيت_إلى_يدس_قيمة` | `ifctester.facet.Facet.to_ids_value` | دالة |
| `يفكتيستير_فاسيت_فاسيت_اسديكت` | `ifctester.facet.Facet.asdict` | دالة |
| `يفكتيستير_فاسيت_فاسيت_بارس` | `ifctester.facet.Facet.parse` | دالة |
| `يفكتيستير_فاسيت_فاسيت_جلب_وساج` | `ifctester.facet.Facet.get_usage` | دالة |
| `يفكتيستير_فاسيت_فاسيت_صفّي` | `ifctester.facet.Facet.filter` | دالة |
| `يفكتيستير_فاسيت_فاسيت_فيلور` | `ifctester.facet.FacetFailure` | دالة |
| `يفكتيستير_فاسيت_كاست_إلى_قيمة` | `ifctester.facet.cast_to_value` | دالة |
| `يفكتيستير_فاسيت_كلاسيفيكاتيون` | `ifctester.facet.Classification` | دالة |
| `يفكتيستير_فاسيت_كلاسيفيكاتيون_صفّي` | `ifctester.facet.Classification.filter` | دالة |
| `يفكتيستير_فاسيت_كلاسيفيكاتيون_نتيجة` | `ifctester.facet.ClassificationResult` | دالة |
| `يفكتيستير_فاسيت_كلاسيفيكاتيون_نتيجة_إلى_نص` | `ifctester.facet.ClassificationResult.to_string` | دالة |
| `يفكتيستير_فاسيت_ماتيريال` | `ifctester.facet.Material` | دالة |
| `يفكتيستير_فاسيت_ماتيريال_صفّي` | `ifctester.facet.Material.filter` | دالة |
| `يفكتيستير_فاسيت_ماتيريال_نتيجة` | `ifctester.facet.MaterialResult` | دالة |
| `يفكتيستير_فاسيت_ماتيريال_نتيجة_إلى_نص` | `ifctester.facet.MaterialResult.to_string` | دالة |
| `يفكتيستير_فاسيت_نتيجة` | `ifctester.facet.Result` | دالة |
| `يفكتيستير_فاسيت_نتيجة_إلى_نص` | `ifctester.facet.Result.to_string` | دالة |
| `يفكتيستير_فاسيت_هل_كس` | `ifctester.facet.is_x` | دالة |
| `يفكتيستير_فاسيت_ينتيتي` | `ifctester.facet.Entity` | دالة |
| `يفكتيستير_فاسيت_ينتيتي_صفّي` | `ifctester.facet.Entity.filter` | دالة |
| `يفكتيستير_فاسيت_ينتيتي_نتيجة` | `ifctester.facet.EntityResult` | دالة |
| `يفكتيستير_فاسيت_ينتيتي_نتيجة_إلى_نص` | `ifctester.facet.EntityResult.to_string` | دالة |
| `يفكتيستير_ويباب_سيرف_اسيتس` | `ifctester.webapp.serve.assets` | دالة |
| `يفكتيستير_ويباب_سيرف_جلب_ستاتيك_فولدير` | `ifctester.webapp.serve.get_static_folder` | دالة |
| `يفكتيستير_ويباب_سيرف_ستاتيك_فيليس` | `ifctester.webapp.serve.static_files` | دالة |
| `يفكتيستير_ويباب_سيرف_فهرس` | `ifctester.webapp.serve.index` | دالة |
| `يفكتيستير_ويباب_سيرف_نوت_فاوند` | `ifctester.webapp.serve.not_found` | دالة |
| `يفكتيستير_يدس_افتح` | `ifctester.ids.open` | دالة |
| `يفكتيستير_يدس_جلب_ستشيما` | `ifctester.ids.get_schema` | دالة |
| `يفكتيستير_يدس_سبيسيفيكاتيون` | `ifctester.ids.Specification` | دالة |
| `يفكتيستير_يدس_سبيسيفيكاتيون_اسديكت` | `ifctester.ids.Specification.asdict` | دالة |
| `يفكتيستير_يدس_سبيسيفيكاتيون_بارس` | `ifctester.ids.Specification.parse` | دالة |
| `يفكتيستير_يدس_سبيسيفيكاتيون_بارس_كلاوس` | `ifctester.ids.Specification.parse_clause` | دالة |
| `يفكتيستير_يدس_سبيسيفيكاتيون_تشيك_يفك_فيرسيون` | `ifctester.ids.Specification.check_ifc_version` | دالة |
| `يفكتيستير_يدس_سبيسيفيكاتيون_جلب_وساج` | `ifctester.ids.Specification.get_usage` | دالة |
| `يفكتيستير_يدس_سبيسيفيكاتيون_ريسيت_ستاتوس` | `ifctester.ids.Specification.reset_status` | دالة |
| `يفكتيستير_يدس_سبيسيفيكاتيون_ضبط_وساج` | `ifctester.ids.Specification.set_usage` | دالة |
| `يفكتيستير_يدس_سبيسيفيكاتيون_فاليدات` | `ifctester.ids.Specification.validate` | دالة |
| `يفكتيستير_يدس_فروم_نص` | `ifctester.ids.from_string` | دالة |
| `يفكتيستير_يدس_يدس` | `ifctester.ids.Ids` | دالة |
| `يفكتيستير_يدس_يدس_إلى_كسمل` | `ifctester.ids.Ids.to_xml` | دالة |
| `يفكتيستير_يدس_يدس_إلى_نص` | `ifctester.ids.Ids.to_string` | دالة |
| `يفكتيستير_يدس_يدس_اسديكت` | `ifctester.ids.Ids.asdict` | دالة |
| `يفكتيستير_يدس_يدس_بارس` | `ifctester.ids.Ids.parse` | دالة |
| `يفكتيستير_يدس_يدس_فاليدات` | `ifctester.ids.Ids.validate` | دالة |
| `يفكتيستير_يدس_يدس_كسمل_فاليداتيون_خطأ` | `ifctester.ids.IdsXmlValidationError` | دالة |
| `يفكتيستير_ريبورتير_سقليت_ستشيما` | `ifctester.reporter.Sqlite.SCHEMA` | ثابت |
| `يفكتيستير_ريبورتير_سقليت_ستشيما_فيرسيون` | `ifctester.reporter.Sqlite.SCHEMA_VERSION` | ثابت |
| `يفكتيستير_ريبورتير_سقليت_ينديكسيس` | `ifctester.reporter.Sqlite.INDEXES` | ثابت |
| `يفكتيستير_فاسيت_TYPE_تشيكينج` | `ifctester.facet.TYPE_CHECKING` | ثابت |
| `يفكتيستير_ويباب_سيرف_ستاتيك_فولدير` | `ifctester.webapp.serve.STATIC_FOLDER` | ثابت |
