"""مولّد تلقائياً — مكتبة open_compute لـ APL.

مكتبة open_compute للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية open_compute، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

OPEN_COMPUTE_FUNCS = {
    "مكتبة_أنواع_FHIR_باتينت_بيانات": "open_compute.types.FHIRPatientData",
    "مكتبة_أنواع_باتينت_جاورني": "open_compute.types.PatientJourney",
    "مكتبة_أنواع_جاورني_ستاج": "open_compute.types.JourneyStage",
    "مكتبة_اجينتس_ي_جاورني_إلى_فهير_AI_جاورني_إلى_FHIR": "open_compute.agents.ai_journey_to_fhir.AIJourneyToFHIR",
    "مكتبة_اجينتس_ي_جاورني_إلى_فهير_AI_جاورني_إلى_FHIR_جينيرات_فروم_جاورني": "open_compute.agents.ai_journey_to_fhir.AIJourneyToFHIR.generate_from_journey",
    "مكتبة_اجينتس_ي_جاورني_إلى_فهير_جينيرات_فهير_فروم_جاورني": "open_compute.agents.ai_journey_to_fhir.generate_fhir_from_journey",
    "مكتبة_اجينتس_ي_جاورني_إلى_فهير_جينيراتيون_بلان": "open_compute.agents.ai_journey_to_fhir.GenerationPlan",
    "مكتبة_اجينتس_ي_جاورني_إلى_فهير_جينيراتيون_نتيجة": "open_compute.agents.ai_journey_to_fhir.GenerationResult",
    "مكتبة_وتيلس_فهير_بيانات_لودير_FHIR_بيانات_لودير": "open_compute.utils.fhir_data_loader.FHIRDataLoader",
    "مكتبة_وتيلس_فهير_بيانات_لودير_FHIR_بيانات_لودير_جلب_ريساورك_بروفيل": "open_compute.utils.fhir_data_loader.FHIRDataLoader.get_resource_profile",
    "مكتبة_وتيلس_فهير_بيانات_لودير_FHIR_بيانات_لودير_جلب_ريساورك_ديفينيتيون": "open_compute.utils.fhir_data_loader.FHIRDataLoader.get_resource_definition",
    "مكتبة_وتيلس_فهير_بيانات_لودير_FHIR_بيانات_لودير_جلب_ريكويريد_فيلدس": "open_compute.utils.fhir_data_loader.FHIRDataLoader.get_required_fields",
    "مكتبة_وتيلس_فهير_بيانات_لودير_FHIR_بيانات_لودير_جلب_سيرتش_باراميتيرس_فور_ريساورك": "open_compute.utils.fhir_data_loader.FHIRDataLoader.get_search_parameters_for_resource",
    "مكتبة_وتيلس_فهير_بيانات_لودير_FHIR_بيانات_لودير_جلب_فالويسيت_فور_يليمينت": "open_compute.utils.fhir_data_loader.FHIRDataLoader.get_valueset_for_element",
    "مكتبة_وتيلس_فهير_بيانات_لودير_FHIR_بيانات_لودير_جلب_فاليد_كوديس_فور_يليمينت": "open_compute.utils.fhir_data_loader.FHIRDataLoader.get_valid_codes_for_element",
    "مكتبة_وتيلس_فهير_بيانات_لودير_FHIR_بيانات_لودير_فورمات_ينهانسيد_كونتيكست_فور_برومبت": "open_compute.utils.fhir_data_loader.FHIRDataLoader.format_enhanced_context_for_prompt",
    "مكتبة_وتيلس_فهير_بيانات_لودير_FHIR_بيانات_لودير_هل_لوديد": "open_compute.utils.fhir_data_loader.FHIRDataLoader.is_loaded",
    "مكتبة_وتيلس_فهير_بيانات_لودير_جلب_بيانات_لودير": "open_compute.utils.fhir_data_loader.get_data_loader",
    "مكتبة_وتيلس_فهير_ستشيما_لودير_FHIR_ستشيما_لودير": "open_compute.utils.fhir_schema_loader.FHIRSchemaLoader",
    "مكتبة_وتيلس_فهير_ستشيما_لودير_FHIR_ستشيما_لودير_جلب_ريساورك_بروبيرتيس": "open_compute.utils.fhir_schema_loader.FHIRSchemaLoader.get_resource_properties",
    "مكتبة_وتيلس_فهير_ستشيما_لودير_FHIR_ستشيما_لودير_جلب_ريساورك_ديفينيتيون": "open_compute.utils.fhir_schema_loader.FHIRSchemaLoader.get_resource_definition",
    "مكتبة_وتيلس_فهير_ستشيما_لودير_FHIR_ستشيما_لودير_جلب_ريكويريد_فيلدس": "open_compute.utils.fhir_schema_loader.FHIRSchemaLoader.get_required_fields",
    "مكتبة_وتيلس_فهير_ستشيما_لودير_FHIR_ستشيما_لودير_جلب_يكسامبل_ستروكتور": "open_compute.utils.fhir_schema_loader.FHIRSchemaLoader.get_example_structure",
    "مكتبة_وتيلس_فهير_ستشيما_لودير_FHIR_ستشيما_لودير_فورمات_ستشيما_فور_برومبت": "open_compute.utils.fhir_schema_loader.FHIRSchemaLoader.format_schema_for_prompt",
    "مكتبة_وتيلس_فهير_ستشيما_لودير_FHIR_ستشيما_لودير_هل_لوديد": "open_compute.utils.fhir_schema_loader.FHIRSchemaLoader.is_loaded",
    "مكتبة_وتيلس_فهير_ستشيما_لودير_جلب_ستشيما_لودير": "open_compute.utils.fhir_schema_loader.get_schema_loader",
    "مكتبة_وتيلس_فهير_فاليداتور_FHIR_فاليداتور": "open_compute.utils.fhir_validator.FHIRValidator",
    "مكتبة_وتيلس_فهير_فاليداتور_FHIR_فاليداتور_فاليدات": "open_compute.utils.fhir_validator.FHIRValidator.validate",
    "مكتبة_وتيلس_فهير_فاليداتور_FHIR_فاليداتور_فاليدات_بوندل": "open_compute.utils.fhir_validator.FHIRValidator.validate_bundle",
    "مكتبة_وتيلس_فهير_فاليداتور_FHIR_فاليداتور_فاليدات_فروم_ملف": "open_compute.utils.fhir_validator.FHIRValidator.validate_from_file",
    "مكتبة_وتيلس_فهير_فاليداتور_FHIR_فاليداتيون_خطأ": "open_compute.utils.fhir_validator.FHIRValidationError",
    "مكتبة_وتيلس_فهير_فاليداتور_بوندل_فاليداتيون_نتيجة": "open_compute.utils.fhir_validator.BundleValidationResult",
    "مكتبة_وتيلس_فهير_فاليداتور_بوندل_فاليداتيون_نتيجة_إلى_قاموس": "open_compute.utils.fhir_validator.BundleValidationResult.to_dict",
    "مكتبة_وتيلس_فهير_فاليداتور_فاليدات_فهير_ريساورك": "open_compute.utils.fhir_validator.validate_fhir_resource",
    "مكتبة_وتيلس_فهير_فاليداتور_فاليداتيون_نتيجة": "open_compute.utils.fhir_validator.ValidationResult",
    "مكتبة_وتيلس_فهير_فاليداتور_فاليداتيون_نتيجة_إلى_قاموس": "open_compute.utils.fhir_validator.ValidationResult.to_dict",
}

OPEN_COMPUTE_CONSTS = {
    "مكتبة_أنواع_US_CORE_STU_TO_URL": "open_compute.types.US_CORE_STU_TO_URL",
}

IMPORT_MODULES = ['open_compute', 'open_compute.agents.ai_journey_to_fhir', 'open_compute.agents.journey_to_fhir', 'open_compute.types', 'open_compute.utils.fhir_data_loader', 'open_compute.utils.fhir_schema_loader', 'open_compute.utils.fhir_validator']
IMPORT_CHECK = r"(?<![\w.])(?:open_compute)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

OPEN_COMPUTE_HELP = [
    "# open_compute - مكتبة open_compute للغة APL",
]

_OPEN_COMPUTE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _open_compute_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in OPEN_COMPUTE_CONSTS:
        return OPEN_COMPUTE_CONSTS[word]
    if word in OPEN_COMPUTE_FUNCS:
        return OPEN_COMPUTE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def OPEN_COMPUTE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _OPEN_COMPUTE_TOKEN.sub(_open_compute_replace, text)
