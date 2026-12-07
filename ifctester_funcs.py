"""مولّد تلقائياً — مكتبة ifctester لـ APL.

مكتبة ifctester للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية ifctester، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

IFCTESTER_FUNCS = {
    "يفكتيستير_ريبورتير_بكف": "ifctester.reporter.Bcf",
    "يفكتيستير_ريبورتير_بكف_إلى_ملف": "ifctester.reporter.Bcf.to_file",
    "يفكتيستير_ريبورتير_بكف_ريبورت_فيليد_ينتيتيس": "ifctester.reporter.Bcf.report_failed_entities",
    "يفكتيستير_ريبورتير_تكست": "ifctester.reporter.Txt",
    "يفكتيستير_ريبورتير_تكست_إلى_ملف": "ifctester.reporter.Txt.to_file",
    "يفكتيستير_ريبورتير_تكست_إلى_نص": "ifctester.reporter.Txt.to_string",
    "يفكتيستير_ريبورتير_تكست_برينت": "ifctester.reporter.Txt.print",
    "يفكتيستير_ريبورتير_جسون": "ifctester.reporter.Json",
    "يفكتيستير_ريبورتير_جسون_إلى_ملف": "ifctester.reporter.Json.to_file",
    "يفكتيستير_ريبورتير_جسون_إلى_نص": "ifctester.reporter.Json.to_string",
    "يفكتيستير_ريبورتير_جسون_ريبورت": "ifctester.reporter.Json.report",
    "يفكتيستير_ريبورتير_جسون_ريبورت_ابليكابل_ينتيتيس": "ifctester.reporter.Json.report_applicable_entities",
    "يفكتيستير_ريبورتير_جسون_ريبورت_باسيد_ينتيتيس": "ifctester.reporter.Json.report_passed_entities",
    "يفكتيستير_ريبورتير_جسون_ريبورت_سبيسيفيكاتيون": "ifctester.reporter.Json.report_specification",
    "يفكتيستير_ريبورتير_جسون_ريبورت_فيليد_ينتيتيس": "ifctester.reporter.Json.report_failed_entities",
    "يفكتيستير_ريبورتير_جسون_ينكود": "ifctester.reporter.Json.encode",
    "يفكتيستير_ريبورتير_جلب_ريكويريمينت_لابيل_قيمة": "ifctester.reporter.get_requirement_label_value",
    "يفكتيستير_ريبورتير_جلب_كارديناليتي": "ifctester.reporter.get_cardinality",
    "يفكتيستير_ريبورتير_ريبورتير": "ifctester.reporter.Reporter",
    "يفكتيستير_ريبورتير_ريبورتير_إلى_نص": "ifctester.reporter.Reporter.to_string",
    "يفكتيستير_ريبورتير_ريبورتير_اكتب": "ifctester.reporter.Reporter.write",
    "يفكتيستير_ريبورتير_ريبورتير_ريبورت": "ifctester.reporter.Reporter.report",
    "يفكتيستير_ريبورتير_ريسولتس": "ifctester.reporter.Results",
    "يفكتيستير_ريبورتير_ريسولتس_ريكويريمينت": "ifctester.reporter.ResultsRequirement",
    "يفكتيستير_ريبورتير_ريسولتس_سبيسيفيكاتيون": "ifctester.reporter.ResultsSpecification",
    "يفكتيستير_ريبورتير_ريسولتس_ينتيتي": "ifctester.reporter.ResultsEntity",
    "يفكتيستير_ريبورتير_سقليت": "ifctester.reporter.Sqlite",
    "يفكتيستير_ريبورتير_سقليت_إلى_ملف": "ifctester.reporter.Sqlite.to_file",
    "يفكتيستير_ريبورتير_سقليت_إلى_نص": "ifctester.reporter.Sqlite.to_string",
    "يفكتيستير_ريبورتير_سقليت_اكتب_ريكويريمينت": "ifctester.reporter.Sqlite.write_requirement",
    "يفكتيستير_ريبورتير_سقليت_اكتب_سبيسيفيكاتيون": "ifctester.reporter.Sqlite.write_specification",
    "يفكتيستير_ريبورتير_سقليت_اكتب_ميتا": "ifctester.reporter.Sqlite.write_meta",
    "يفكتيستير_ريبورتير_سقليت_تكرار_ينتيتي_روس": "ifctester.reporter.Sqlite.iter_entity_rows",
    "يفكتيستير_ريبورتير_سقليت_جلب_ريسون_يد": "ifctester.reporter.Sqlite.get_reason_id",
    "يفكتيستير_ريبورتير_سقليت_جلب_ينتيتي_رو": "ifctester.reporter.Sqlite.get_entity_row",
    "يفكتيستير_ريبورتير_سقليت_ريبورت": "ifctester.reporter.Sqlite.report",
    "يفكتيستير_ريبورتير_كونسول": "ifctester.reporter.Console",
    "يفكتيستير_ريبورتير_كونسول_برينت": "ifctester.reporter.Console.print",
    "يفكتيستير_ريبورتير_كونسول_ريبورت": "ifctester.reporter.Console.report",
    "يفكتيستير_ريبورتير_كونسول_ريبورت_ريسون": "ifctester.reporter.Console.report_reason",
    "يفكتيستير_ريبورتير_كونسول_ريبورت_سبيسيفيكاتيون": "ifctester.reporter.Console.report_specification",
    "يفكتيستير_ريبورتير_كونسول_ضبط_ستيل": "ifctester.reporter.Console.set_style",
    "يفكتيستير_ريبورتير_هتمل": "ifctester.reporter.Html",
    "يفكتيستير_ريبورتير_هتمل_إلى_ملف": "ifctester.reporter.Html.to_file",
    "يفكتيستير_ريبورتير_هتمل_إلى_نص": "ifctester.reporter.Html.to_string",
    "يفكتيستير_ريبورتير_هتمل_جمّع_حسب_نوع": "ifctester.reporter.Html.group_by_type",
    "يفكتيستير_ريبورتير_هتمل_حد_ينتيتيس": "ifctester.reporter.Html.limit_entities",
    "يفكتيستير_ريبورتير_هتمل_ريبورت": "ifctester.reporter.Html.report",
    "يفكتيستير_ريبورتير_ودس": "ifctester.reporter.Ods",
    "يفكتيستير_ريبورتير_ودس_إلى_ملف": "ifctester.reporter.Ods.to_file",
    "يفكتيستير_ريبورتير_ودس_سوماري": "ifctester.reporter.OdsSummary",
    "يفكتيستير_ريبورتير_ودس_سوماري_إلى_ملف": "ifctester.reporter.OdsSummary.to_file",
    "يفكتيستير_ريبورتير_ودس_سوماري_يكسيل_ساف_سبريدشيت_اسم": "ifctester.reporter.OdsSummary.excel_safe_spreadsheet_name",
    "يفكتيستير_ريبورتير_ودس_يكسيل_ساف_سبريدشيت_اسم": "ifctester.reporter.Ods.excel_safe_spreadsheet_name",
    "يفكتيستير_فاسيت_اتريبوت": "ifctester.facet.Attribute",
    "يفكتيستير_فاسيت_اتريبوت_صفّي": "ifctester.facet.Attribute.filter",
    "يفكتيستير_فاسيت_اتريبوت_نتيجة": "ifctester.facet.AttributeResult",
    "يفكتيستير_فاسيت_اتريبوت_نتيجة_إلى_نص": "ifctester.facet.AttributeResult.to_string",
    "يفكتيستير_فاسيت_بروبيرتي": "ifctester.facet.Property",
    "يفكتيستير_فاسيت_بروبيرتي_جلب_بروبيرتيس": "ifctester.facet.Property.get_properties",
    "يفكتيستير_فاسيت_بروبيرتي_صفّي": "ifctester.facet.Property.filter",
    "يفكتيستير_فاسيت_بروبيرتي_نتيجة": "ifctester.facet.PropertyResult",
    "يفكتيستير_فاسيت_بروبيرتي_نتيجة_إلى_نص": "ifctester.facet.PropertyResult.to_string",
    "يفكتيستير_فاسيت_جزء_من": "ifctester.facet.PartOf",
    "يفكتيستير_فاسيت_جزء_من_اسديكت": "ifctester.facet.PartOf.asdict",
    "يفكتيستير_فاسيت_جزء_من_بارس": "ifctester.facet.PartOf.parse",
    "يفكتيستير_فاسيت_جزء_من_جلب_بارينت": "ifctester.facet.PartOf.get_parent",
    "يفكتيستير_فاسيت_جزء_من_صفّي": "ifctester.facet.PartOf.filter",
    "يفكتيستير_فاسيت_جزء_من_نتيجة": "ifctester.facet.PartOfResult",
    "يفكتيستير_فاسيت_جزء_من_نتيجة_إلى_نص": "ifctester.facet.PartOfResult.to_string",
    "يفكتيستير_فاسيت_ريستريكتيون": "ifctester.facet.Restriction",
    "يفكتيستير_فاسيت_ريستريكتيون_اسديكت": "ifctester.facet.Restriction.asdict",
    "يفكتيستير_فاسيت_ريستريكتيون_بارس": "ifctester.facet.Restriction.parse",
    "يفكتيستير_فاسيت_فاسيت": "ifctester.facet.Facet",
    "يفكتيستير_فاسيت_فاسيت_إلى_نص": "ifctester.facet.Facet.to_string",
    "يفكتيستير_فاسيت_فاسيت_إلى_يدس_قيمة": "ifctester.facet.Facet.to_ids_value",
    "يفكتيستير_فاسيت_فاسيت_اسديكت": "ifctester.facet.Facet.asdict",
    "يفكتيستير_فاسيت_فاسيت_بارس": "ifctester.facet.Facet.parse",
    "يفكتيستير_فاسيت_فاسيت_جلب_وساج": "ifctester.facet.Facet.get_usage",
    "يفكتيستير_فاسيت_فاسيت_صفّي": "ifctester.facet.Facet.filter",
    "يفكتيستير_فاسيت_فاسيت_فيلور": "ifctester.facet.FacetFailure",
    "يفكتيستير_فاسيت_كاست_إلى_قيمة": "ifctester.facet.cast_to_value",
    "يفكتيستير_فاسيت_كلاسيفيكاتيون": "ifctester.facet.Classification",
    "يفكتيستير_فاسيت_كلاسيفيكاتيون_صفّي": "ifctester.facet.Classification.filter",
    "يفكتيستير_فاسيت_كلاسيفيكاتيون_نتيجة": "ifctester.facet.ClassificationResult",
    "يفكتيستير_فاسيت_كلاسيفيكاتيون_نتيجة_إلى_نص": "ifctester.facet.ClassificationResult.to_string",
    "يفكتيستير_فاسيت_ماتيريال": "ifctester.facet.Material",
    "يفكتيستير_فاسيت_ماتيريال_صفّي": "ifctester.facet.Material.filter",
    "يفكتيستير_فاسيت_ماتيريال_نتيجة": "ifctester.facet.MaterialResult",
    "يفكتيستير_فاسيت_ماتيريال_نتيجة_إلى_نص": "ifctester.facet.MaterialResult.to_string",
    "يفكتيستير_فاسيت_نتيجة": "ifctester.facet.Result",
    "يفكتيستير_فاسيت_نتيجة_إلى_نص": "ifctester.facet.Result.to_string",
    "يفكتيستير_فاسيت_هل_كس": "ifctester.facet.is_x",
    "يفكتيستير_فاسيت_ينتيتي": "ifctester.facet.Entity",
    "يفكتيستير_فاسيت_ينتيتي_صفّي": "ifctester.facet.Entity.filter",
    "يفكتيستير_فاسيت_ينتيتي_نتيجة": "ifctester.facet.EntityResult",
    "يفكتيستير_فاسيت_ينتيتي_نتيجة_إلى_نص": "ifctester.facet.EntityResult.to_string",
    "يفكتيستير_ويباب_سيرف_اسيتس": "ifctester.webapp.serve.assets",
    "يفكتيستير_ويباب_سيرف_جلب_ستاتيك_فولدير": "ifctester.webapp.serve.get_static_folder",
    "يفكتيستير_ويباب_سيرف_ستاتيك_فيليس": "ifctester.webapp.serve.static_files",
    "يفكتيستير_ويباب_سيرف_فهرس": "ifctester.webapp.serve.index",
    "يفكتيستير_ويباب_سيرف_نوت_فاوند": "ifctester.webapp.serve.not_found",
    "يفكتيستير_يدس_افتح": "ifctester.ids.open",
    "يفكتيستير_يدس_جلب_ستشيما": "ifctester.ids.get_schema",
    "يفكتيستير_يدس_سبيسيفيكاتيون": "ifctester.ids.Specification",
    "يفكتيستير_يدس_سبيسيفيكاتيون_اسديكت": "ifctester.ids.Specification.asdict",
    "يفكتيستير_يدس_سبيسيفيكاتيون_بارس": "ifctester.ids.Specification.parse",
    "يفكتيستير_يدس_سبيسيفيكاتيون_بارس_كلاوس": "ifctester.ids.Specification.parse_clause",
    "يفكتيستير_يدس_سبيسيفيكاتيون_تشيك_يفك_فيرسيون": "ifctester.ids.Specification.check_ifc_version",
    "يفكتيستير_يدس_سبيسيفيكاتيون_جلب_وساج": "ifctester.ids.Specification.get_usage",
    "يفكتيستير_يدس_سبيسيفيكاتيون_ريسيت_ستاتوس": "ifctester.ids.Specification.reset_status",
    "يفكتيستير_يدس_سبيسيفيكاتيون_ضبط_وساج": "ifctester.ids.Specification.set_usage",
    "يفكتيستير_يدس_سبيسيفيكاتيون_فاليدات": "ifctester.ids.Specification.validate",
    "يفكتيستير_يدس_فروم_نص": "ifctester.ids.from_string",
    "يفكتيستير_يدس_يدس": "ifctester.ids.Ids",
    "يفكتيستير_يدس_يدس_إلى_كسمل": "ifctester.ids.Ids.to_xml",
    "يفكتيستير_يدس_يدس_إلى_نص": "ifctester.ids.Ids.to_string",
    "يفكتيستير_يدس_يدس_اسديكت": "ifctester.ids.Ids.asdict",
    "يفكتيستير_يدس_يدس_بارس": "ifctester.ids.Ids.parse",
    "يفكتيستير_يدس_يدس_فاليدات": "ifctester.ids.Ids.validate",
    "يفكتيستير_يدس_يدس_كسمل_فاليداتيون_خطأ": "ifctester.ids.IdsXmlValidationError",
}

IFCTESTER_CONSTS = {
    "يفكتيستير_ريبورتير_سقليت_ستشيما": "ifctester.reporter.Sqlite.SCHEMA",
    "يفكتيستير_ريبورتير_سقليت_ستشيما_فيرسيون": "ifctester.reporter.Sqlite.SCHEMA_VERSION",
    "يفكتيستير_ريبورتير_سقليت_ينديكسيس": "ifctester.reporter.Sqlite.INDEXES",
    "يفكتيستير_فاسيت_TYPE_تشيكينج": "ifctester.facet.TYPE_CHECKING",
    "يفكتيستير_ويباب_سيرف_ستاتيك_فولدير": "ifctester.webapp.serve.STATIC_FOLDER",
}

IMPORT_MODULES = ['ifctester', 'ifctester.facet', 'ifctester.ids', 'ifctester.reporter', 'ifctester.webapp.serve']
IMPORT_CHECK = r"(?<![\w.])(?:ifctester)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

IFCTESTER_HELP = [
    "# ifctester - مكتبة ifctester للغة APL",
]

_IFCTESTER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _ifctester_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in IFCTESTER_CONSTS:
        return IFCTESTER_CONSTS[word]
    if word in IFCTESTER_FUNCS:
        return IFCTESTER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def IFCTESTER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _IFCTESTER_TOKEN.sub(_ifctester_replace, text)
