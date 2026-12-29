Last updated: 2026-12-04

# مكتبة func_args للغة APL

مكتبة func_args للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `func_args`.

## التثبيت

```
عمار مكتبة تحميل func_args
```

أو من داخل مشروعك:

```apl
استورد func_args
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `func_args`، فلازم تكون متسطبة:

```
pip install func_args
```

## الكلمات اللي بتضيفها

**14 عنصراً عربياً** (الدوال: 13، الثوابت: 1).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `فونك_ارجس_ارج_احذف_وبتيونال` | `func_args.arg.remove_optional` | دالة |
| `فونك_ارجس_ارج_بريبار_كوارجس` | `func_args.arg.prepare_kwargs` | دالة |
| `فونك_ارجس_ارج_تشيك_ريكويريد` | `func_args.arg.check_required` | دالة |
| `فونك_ارجس_داتاكلاس_أساس_فروزين_موديل` | `func_args.dataclass.BaseFrozenModel` | دالة |
| `فونك_ارجس_داتاكلاس_أساس_موديل` | `func_args.dataclass.BaseModel` | دالة |
| `فونك_ارجس_داتاكلاس_أساس_موديل_ميكسين` | `func_args.dataclass.BaseModelMixin` | دالة |
| `فونك_ارجس_داتاكلاس_أساس_موديل_ميكسين_إلى_قاموس` | `func_args.dataclass.BaseModelMixin.to_dict` | دالة |
| `فونك_ارجس_داتاكلاس_أساس_موديل_ميكسين_إلى_كوارجس` | `func_args.dataclass.BaseModelMixin.to_kwargs` | دالة |
| `فونك_ارجس_فيندور_بيتيست_كوف_هيلبير_تيمب_كود` | `func_args.vendor.pytest_cov_helper.temp_cwd` | دالة |
| `فونك_ارجس_فيندور_بيتيست_كوف_هيلبير_شغّل_كوف_تيست` | `func_args.vendor.pytest_cov_helper.run_cov_test` | دالة |
| `فونك_ارجس_فيندور_بيتيست_كوف_هيلبير_شغّل_ونيت_تيست` | `func_args.vendor.pytest_cov_helper.run_unit_test` | دالة |
| `فونك_ارجس_فيندور_سينتينيل_إنشاء` | `func_args.vendor.sentinel.create` | دالة |
| `فونك_ارجس_يكسك_بارام_خطأ` | `func_args.exc.ParamError` | دالة |
| `فونك_ارجس_باثس_باكاج_NAME` | `func_args.paths.PACKAGE_NAME` | ثابت |
