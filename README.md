# مكتبة mkdocs_caption للغة APL

مكتبة mkdocs_caption للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `mkdocs_caption`.

## التثبيت

```
عمار مكتبة تحميل mkdocs_caption
```

أو من داخل مشروعك:

```apl
استورد mkdocs_caption
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `mkdocs_caption`، فلازم تكون متسطبة:

```
pip install mkdocs-caption
```

## الكلمات اللي بتضيفها

**38 عنصراً عربياً** (الدوال: 31، الثوابت: 7).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `مكدوكس_كابتيون_إعداد_حدّث_إعداد` | `mkdocs_caption.config.update_config` | دالة |
| `مكدوكس_كابتيون_إعداد_فيجور_كابتيون` | `mkdocs_caption.config.FigureCaption` | دالة |
| `مكدوكس_كابتيون_إعداد_كابتيون_إعداد` | `mkdocs_caption.config.CaptionConfig` | دالة |
| `مكدوكس_كابتيون_إعداد_يدينتيفير_كابتيون` | `mkdocs_caption.config.IdentifierCaption` | دالة |
| `مكدوكس_كابتيون_إعداد_يدينتيفير_كابتيون_جلب_افتراضي_يد` | `mkdocs_caption.config.IdentifierCaption.get_default_id` | دالة |
| `مكدوكس_كابتيون_إعداد_يدينتيفير_كابتيون_جلب_ريفيرينك_نص` | `mkdocs_caption.config.IdentifierCaption.get_reference_text` | دالة |
| `مكدوكس_كابتيون_إعداد_يدينتيفير_كابتيون_جلب_كابتيون_بريفيكس` | `mkdocs_caption.config.IdentifierCaption.get_caption_prefix` | دالة |
| `مكدوكس_كابتيون_إعداد_يدينتيفير_كابتيون_جلب_ماركدون_يدينتيفير` | `mkdocs_caption.config.IdentifierCaption.get_markdown_identifier` | دالة |
| `مكدوكس_كابتيون_بلوجين_كابتيون_بلوجين` | `mkdocs_caption.plugin.CaptionPlugin` | دالة |
| `مكدوكس_كابتيون_بلوجين_كابتيون_بلوجين_عند_إعداد` | `mkdocs_caption.plugin.CaptionPlugin.on_config` | دالة |
| `مكدوكس_كابتيون_بلوجين_كابتيون_بلوجين_عند_باج_كونتينت` | `mkdocs_caption.plugin.CaptionPlugin.on_page_content` | دالة |
| `مكدوكس_كابتيون_بلوجين_كابتيون_بلوجين_عند_باج_ماركدون` | `mkdocs_caption.plugin.CaptionPlugin.on_page_markdown` | دالة |
| `مكدوكس_كابتيون_بلوجين_كابتيون_بلوجين_عند_بوست_باج` | `mkdocs_caption.plugin.CaptionPlugin.on_post_page` | دالة |
| `مكدوكس_كابتيون_بوست_بروسيسور_بوست_بروسيسور` | `mkdocs_caption.post_processor.PostProcessor` | دالة |
| `مكدوكس_كابتيون_بوست_بروسيسور_بوست_بروسيسور_بوست_بروسيس` | `mkdocs_caption.post_processor.PostProcessor.post_process` | دالة |
| `مكدوكس_كابتيون_بوست_بروسيسور_بوست_بروسيسور_ريجيستير_تارجيت` | `mkdocs_caption.post_processor.PostProcessor.register_target` | دالة |
| `مكدوكس_كابتيون_تابل_بريبروسيس_ماركدون` | `mkdocs_caption.table.preprocess_markdown` | دالة |
| `مكدوكس_كابتيون_تابل_بوستبروسيس_هتمل` | `mkdocs_caption.table.postprocess_html` | دالة |
| `مكدوكس_كابتيون_كوستوم_بريبروسيس_ماركدون` | `mkdocs_caption.custom.preprocess_markdown` | دالة |
| `مكدوكس_كابتيون_كوستوم_بوستبروسيس_هتمل` | `mkdocs_caption.custom.postprocess_html` | دالة |
| `مكدوكس_كابتيون_لوجير_بلوجين_لوجير` | `mkdocs_caption.logger.PluginLogger` | دالة |
| `مكدوكس_كابتيون_لوجير_بلوجين_لوجير_بروسيس` | `mkdocs_caption.logger.PluginLogger.process` | دالة |
| `مكدوكس_كابتيون_لوجير_جلب_لوجير` | `mkdocs_caption.logger.get_logger` | دالة |
| `مكدوكس_كابتيون_هيلبير_إنشاء_كابتيون_نص` | `mkdocs_caption.helper.create_caption_str` | دالة |
| `مكدوكس_كابتيون_هيلبير_تكرار_كابتيون_يليمينتس` | `mkdocs_caption.helper.iter_caption_elements` | دالة |
| `مكدوكس_كابتيون_هيلبير_كابتيون_معلومات` | `mkdocs_caption.helper.CaptionInfo` | دالة |
| `مكدوكس_كابتيون_هيلبير_وراب_مد_كابتيونس` | `mkdocs_caption.helper.wrap_md_captions` | دالة |
| `مكدوكس_كابتيون_يماج_بريبروسيس_ماركدون` | `mkdocs_caption.image.preprocess_markdown` | دالة |
| `مكدوكس_كابتيون_يماج_بوستبروسيس_هتمل` | `mkdocs_caption.image.postprocess_html` | دالة |
| `مكدوكس_كابتيون_يماج_بوستبروسيس_يماج` | `mkdocs_caption.image.postprocess_image` | دالة |
| `مكدوكس_كابتيون_يماج_وراب_يماج` | `mkdocs_caption.image.wrap_image` | دالة |
| `مكدوكس_كابتيون_بوست_بروسيسور_TYPE_تشيكينج` | `mkdocs_caption.post_processor.TYPE_CHECKING` | ثابت |
| `مكدوكس_كابتيون_تابل_TABLE_كابتيون_TAG` | `mkdocs_caption.table.TABLE_CAPTION_TAG` | ثابت |
| `مكدوكس_كابتيون_تابل_TYPE_تشيكينج` | `mkdocs_caption.table.TYPE_CHECKING` | ثابت |
| `مكدوكس_كابتيون_كوستوم_TYPE_تشيكينج` | `mkdocs_caption.custom.TYPE_CHECKING` | ثابت |
| `مكدوكس_كابتيون_كوستوم_كابتيون_TAG` | `mkdocs_caption.custom.CAPTION_TAG` | ثابت |
| `مكدوكس_كابتيون_يماج_IMG_كابتيون_TAG` | `mkdocs_caption.image.IMG_CAPTION_TAG` | ثابت |
| `مكدوكس_كابتيون_يماج_TYPE_تشيكينج` | `mkdocs_caption.image.TYPE_CHECKING` | ثابت |
