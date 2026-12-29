Last updated: 2026-12-28

# مكتبة open_compute للغة APL

مكتبة open_compute للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `open_compute`.

## التثبيت

```
عمار مكتبة تحميل open_compute
```

أو من داخل مشروعك:

```apl
استورد open_compute
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `open_compute`، فلازم تكون متسطبة:

```
pip install open-compute
```

## الكلمات اللي بتضيفها

**37 عنصراً عربياً** (الدوال: 36، الثوابت: 1).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `مكتبة_أنواع_FHIR_باتينت_بيانات` | `open_compute.types.FHIRPatientData` | دالة |
| `مكتبة_أنواع_باتينت_جاورني` | `open_compute.types.PatientJourney` | دالة |
| `مكتبة_أنواع_جاورني_ستاج` | `open_compute.types.JourneyStage` | دالة |
| `مكتبة_اجينتس_ي_جاورني_إلى_فهير_AI_جاورني_إلى_FHIR` | `open_compute.agents.ai_journey_to_fhir.AIJourneyToFHIR` | دالة |
| `مكتبة_اجينتس_ي_جاورني_إلى_فهير_AI_جاورني_إلى_FHIR_جينيرات_فروم_جاورني` | `open_compute.agents.ai_journey_to_fhir.AIJourneyToFHIR.generate_from_journey` | دالة |
| `مكتبة_اجينتس_ي_جاورني_إلى_فهير_جينيرات_فهير_فروم_جاورني` | `open_compute.agents.ai_journey_to_fhir.generate_fhir_from_journey` | دالة |
| `مكتبة_اجينتس_ي_جاورني_إلى_فهير_جينيراتيون_بلان` | `open_compute.agents.ai_journey_to_fhir.GenerationPlan` | دالة |
| `مكتبة_اجينتس_ي_جاورني_إلى_فهير_جينيراتيون_نتيجة` | `open_compute.agents.ai_journey_to_fhir.GenerationResult` | دالة |
| `مكتبة_وتيلس_فهير_بيانات_لودير_FHIR_بيانات_لودير` | `open_compute.utils.fhir_data_loader.FHIRDataLoader` | دالة |
| `مكتبة_وتيلس_فهير_بيانات_لودير_FHIR_بيانات_لودير_جلب_ريساورك_بروفيل` | `open_compute.utils.fhir_data_loader.FHIRDataLoader.get_resource_profile` | دالة |
| `مكتبة_وتيلس_فهير_بيانات_لودير_FHIR_بيانات_لودير_جلب_ريساورك_ديفينيتيون` | `open_compute.utils.fhir_data_loader.FHIRDataLoader.get_resource_definition` | دالة |
| `مكتبة_وتيلس_فهير_بيانات_لودير_FHIR_بيانات_لودير_جلب_ريكويريد_فيلدس` | `open_compute.utils.fhir_data_loader.FHIRDataLoader.get_required_fields` | دالة |
| `مكتبة_وتيلس_فهير_بيانات_لودير_FHIR_بيانات_لودير_جلب_سيرتش_باراميتيرس_فور_ريساورك` | `open_compute.utils.fhir_data_loader.FHIRDataLoader.get_search_parameters_for_resource` | دالة |
| `مكتبة_وتيلس_فهير_بيانات_لودير_FHIR_بيانات_لودير_جلب_فالويسيت_فور_يليمينت` | `open_compute.utils.fhir_data_loader.FHIRDataLoader.get_valueset_for_element` | دالة |
| `مكتبة_وتيلس_فهير_بيانات_لودير_FHIR_بيانات_لودير_جلب_فاليد_كوديس_فور_يليمينت` | `open_compute.utils.fhir_data_loader.FHIRDataLoader.get_valid_codes_for_element` | دالة |
| `مكتبة_وتيلس_فهير_بيانات_لودير_FHIR_بيانات_لودير_فورمات_ينهانسيد_كونتيكست_فور_برومبت` | `open_compute.utils.fhir_data_loader.FHIRDataLoader.format_enhanced_context_for_prompt` | دالة |
| `مكتبة_وتيلس_فهير_بيانات_لودير_FHIR_بيانات_لودير_هل_لوديد` | `open_compute.utils.fhir_data_loader.FHIRDataLoader.is_loaded` | دالة |
| `مكتبة_وتيلس_فهير_بيانات_لودير_جلب_بيانات_لودير` | `open_compute.utils.fhir_data_loader.get_data_loader` | دالة |
| `مكتبة_وتيلس_فهير_ستشيما_لودير_FHIR_ستشيما_لودير` | `open_compute.utils.fhir_schema_loader.FHIRSchemaLoader` | دالة |
| `مكتبة_وتيلس_فهير_ستشيما_لودير_FHIR_ستشيما_لودير_جلب_ريساورك_بروبيرتيس` | `open_compute.utils.fhir_schema_loader.FHIRSchemaLoader.get_resource_properties` | دالة |
| `مكتبة_وتيلس_فهير_ستشيما_لودير_FHIR_ستشيما_لودير_جلب_ريساورك_ديفينيتيون` | `open_compute.utils.fhir_schema_loader.FHIRSchemaLoader.get_resource_definition` | دالة |
| `مكتبة_وتيلس_فهير_ستشيما_لودير_FHIR_ستشيما_لودير_جلب_ريكويريد_فيلدس` | `open_compute.utils.fhir_schema_loader.FHIRSchemaLoader.get_required_fields` | دالة |
| `مكتبة_وتيلس_فهير_ستشيما_لودير_FHIR_ستشيما_لودير_جلب_يكسامبل_ستروكتور` | `open_compute.utils.fhir_schema_loader.FHIRSchemaLoader.get_example_structure` | دالة |
| `مكتبة_وتيلس_فهير_ستشيما_لودير_FHIR_ستشيما_لودير_فورمات_ستشيما_فور_برومبت` | `open_compute.utils.fhir_schema_loader.FHIRSchemaLoader.format_schema_for_prompt` | دالة |
| `مكتبة_وتيلس_فهير_ستشيما_لودير_FHIR_ستشيما_لودير_هل_لوديد` | `open_compute.utils.fhir_schema_loader.FHIRSchemaLoader.is_loaded` | دالة |
| `مكتبة_وتيلس_فهير_ستشيما_لودير_جلب_ستشيما_لودير` | `open_compute.utils.fhir_schema_loader.get_schema_loader` | دالة |
| `مكتبة_وتيلس_فهير_فاليداتور_FHIR_فاليداتور` | `open_compute.utils.fhir_validator.FHIRValidator` | دالة |
| `مكتبة_وتيلس_فهير_فاليداتور_FHIR_فاليداتور_فاليدات` | `open_compute.utils.fhir_validator.FHIRValidator.validate` | دالة |
| `مكتبة_وتيلس_فهير_فاليداتور_FHIR_فاليداتور_فاليدات_بوندل` | `open_compute.utils.fhir_validator.FHIRValidator.validate_bundle` | دالة |
| `مكتبة_وتيلس_فهير_فاليداتور_FHIR_فاليداتور_فاليدات_فروم_ملف` | `open_compute.utils.fhir_validator.FHIRValidator.validate_from_file` | دالة |
| `مكتبة_وتيلس_فهير_فاليداتور_FHIR_فاليداتيون_خطأ` | `open_compute.utils.fhir_validator.FHIRValidationError` | دالة |
| `مكتبة_وتيلس_فهير_فاليداتور_بوندل_فاليداتيون_نتيجة` | `open_compute.utils.fhir_validator.BundleValidationResult` | دالة |
| `مكتبة_وتيلس_فهير_فاليداتور_بوندل_فاليداتيون_نتيجة_إلى_قاموس` | `open_compute.utils.fhir_validator.BundleValidationResult.to_dict` | دالة |
| `مكتبة_وتيلس_فهير_فاليداتور_فاليدات_فهير_ريساورك` | `open_compute.utils.fhir_validator.validate_fhir_resource` | دالة |
| `مكتبة_وتيلس_فهير_فاليداتور_فاليداتيون_نتيجة` | `open_compute.utils.fhir_validator.ValidationResult` | دالة |
| `مكتبة_وتيلس_فهير_فاليداتور_فاليداتيون_نتيجة_إلى_قاموس` | `open_compute.utils.fhir_validator.ValidationResult.to_dict` | دالة |
| `مكتبة_أنواع_US_CORE_STU_TO_URL` | `open_compute.types.US_CORE_STU_TO_URL` | ثابت |
