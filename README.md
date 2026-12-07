# مكتبة plugincode للغة APL

مكتبة plugincode للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `plugincode`.

## التثبيت

```
عمار مكتبة تحميل plugincode
```

أو من داخل مشروعك:

```apl
استورد plugincode
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `plugincode`، فلازم تكون متسطبة:

```
pip install plugincode
```

## الكلمات اللي بتضيفها

**12 عنصراً عربياً** (الدوال: 11، الثوابت: 1).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بلوجينكود_أساس_بلوجين` | `plugincode.BasePlugin` | دالة |
| `بلوجينكود_أساس_بلوجين_سيتوب` | `plugincode.BasePlugin.setup` | دالة |
| `بلوجينكود_أساس_بلوجين_قنام` | `plugincode.BasePlugin.qname` | دالة |
| `بلوجينكود_أساس_بلوجين_هل_ينابليد` | `plugincode.BasePlugin.is_enabled` | دالة |
| `بلوجينكود_بلوجين_ماناجير` | `plugincode.PluginManager` | دالة |
| `بلوجينكود_بلوجين_ماناجير_حمّل_بلوجينس` | `plugincode.PluginManager.load_plugins` | دالة |
| `بلوجينكود_بلوجين_ماناجير_سيتوب` | `plugincode.PluginManager.setup` | دالة |
| `بلوجينكود_بلوجينكود_خطأ` | `plugincode.PlugincodeError` | دالة |
| `بلوجينكود_كوديباس_بلوجين` | `plugincode.CodebasePlugin` | دالة |
| `بلوجينكود_كوديباس_بلوجين_بروسيس_كوديباس` | `plugincode.CodebasePlugin.process_codebase` | دالة |
| `بلوجينكود_لوجير_ديبوج` | `plugincode.logger_debug` | دالة |
| `بلوجينكود_TRACE` | `plugincode.TRACE` | ثابت |
