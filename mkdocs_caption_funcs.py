"""مولّد تلقائياً — مكتبة mkdocs_caption لـ APL.

مكتبة mkdocs_caption للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية mkdocs_caption، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MKDOCS_CAPTION_FUNCS = {
    "مكدوكس_كابتيون_إعداد_حدّث_إعداد": "mkdocs_caption.config.update_config",
    "مكدوكس_كابتيون_إعداد_فيجور_كابتيون": "mkdocs_caption.config.FigureCaption",
    "مكدوكس_كابتيون_إعداد_كابتيون_إعداد": "mkdocs_caption.config.CaptionConfig",
    "مكدوكس_كابتيون_إعداد_يدينتيفير_كابتيون": "mkdocs_caption.config.IdentifierCaption",
    "مكدوكس_كابتيون_إعداد_يدينتيفير_كابتيون_جلب_افتراضي_يد": "mkdocs_caption.config.IdentifierCaption.get_default_id",
    "مكدوكس_كابتيون_إعداد_يدينتيفير_كابتيون_جلب_ريفيرينك_نص": "mkdocs_caption.config.IdentifierCaption.get_reference_text",
    "مكدوكس_كابتيون_إعداد_يدينتيفير_كابتيون_جلب_كابتيون_بريفيكس": "mkdocs_caption.config.IdentifierCaption.get_caption_prefix",
    "مكدوكس_كابتيون_إعداد_يدينتيفير_كابتيون_جلب_ماركدون_يدينتيفير": "mkdocs_caption.config.IdentifierCaption.get_markdown_identifier",
    "مكدوكس_كابتيون_بلوجين_كابتيون_بلوجين": "mkdocs_caption.plugin.CaptionPlugin",
    "مكدوكس_كابتيون_بلوجين_كابتيون_بلوجين_عند_إعداد": "mkdocs_caption.plugin.CaptionPlugin.on_config",
    "مكدوكس_كابتيون_بلوجين_كابتيون_بلوجين_عند_باج_كونتينت": "mkdocs_caption.plugin.CaptionPlugin.on_page_content",
    "مكدوكس_كابتيون_بلوجين_كابتيون_بلوجين_عند_باج_ماركدون": "mkdocs_caption.plugin.CaptionPlugin.on_page_markdown",
    "مكدوكس_كابتيون_بلوجين_كابتيون_بلوجين_عند_بوست_باج": "mkdocs_caption.plugin.CaptionPlugin.on_post_page",
    "مكدوكس_كابتيون_بوست_بروسيسور_بوست_بروسيسور": "mkdocs_caption.post_processor.PostProcessor",
    "مكدوكس_كابتيون_بوست_بروسيسور_بوست_بروسيسور_بوست_بروسيس": "mkdocs_caption.post_processor.PostProcessor.post_process",
    "مكدوكس_كابتيون_بوست_بروسيسور_بوست_بروسيسور_ريجيستير_تارجيت": "mkdocs_caption.post_processor.PostProcessor.register_target",
    "مكدوكس_كابتيون_تابل_بريبروسيس_ماركدون": "mkdocs_caption.table.preprocess_markdown",
    "مكدوكس_كابتيون_تابل_بوستبروسيس_هتمل": "mkdocs_caption.table.postprocess_html",
    "مكدوكس_كابتيون_كوستوم_بريبروسيس_ماركدون": "mkdocs_caption.custom.preprocess_markdown",
    "مكدوكس_كابتيون_كوستوم_بوستبروسيس_هتمل": "mkdocs_caption.custom.postprocess_html",
    "مكدوكس_كابتيون_لوجير_بلوجين_لوجير": "mkdocs_caption.logger.PluginLogger",
    "مكدوكس_كابتيون_لوجير_بلوجين_لوجير_بروسيس": "mkdocs_caption.logger.PluginLogger.process",
    "مكدوكس_كابتيون_لوجير_جلب_لوجير": "mkdocs_caption.logger.get_logger",
    "مكدوكس_كابتيون_هيلبير_إنشاء_كابتيون_نص": "mkdocs_caption.helper.create_caption_str",
    "مكدوكس_كابتيون_هيلبير_تكرار_كابتيون_يليمينتس": "mkdocs_caption.helper.iter_caption_elements",
    "مكدوكس_كابتيون_هيلبير_كابتيون_معلومات": "mkdocs_caption.helper.CaptionInfo",
    "مكدوكس_كابتيون_هيلبير_وراب_مد_كابتيونس": "mkdocs_caption.helper.wrap_md_captions",
    "مكدوكس_كابتيون_يماج_بريبروسيس_ماركدون": "mkdocs_caption.image.preprocess_markdown",
    "مكدوكس_كابتيون_يماج_بوستبروسيس_هتمل": "mkdocs_caption.image.postprocess_html",
    "مكدوكس_كابتيون_يماج_بوستبروسيس_يماج": "mkdocs_caption.image.postprocess_image",
    "مكدوكس_كابتيون_يماج_وراب_يماج": "mkdocs_caption.image.wrap_image",
}

MKDOCS_CAPTION_CONSTS = {
    "مكدوكس_كابتيون_بوست_بروسيسور_TYPE_تشيكينج": "mkdocs_caption.post_processor.TYPE_CHECKING",
    "مكدوكس_كابتيون_تابل_TABLE_كابتيون_TAG": "mkdocs_caption.table.TABLE_CAPTION_TAG",
    "مكدوكس_كابتيون_تابل_TYPE_تشيكينج": "mkdocs_caption.table.TYPE_CHECKING",
    "مكدوكس_كابتيون_كوستوم_TYPE_تشيكينج": "mkdocs_caption.custom.TYPE_CHECKING",
    "مكدوكس_كابتيون_كوستوم_كابتيون_TAG": "mkdocs_caption.custom.CAPTION_TAG",
    "مكدوكس_كابتيون_يماج_IMG_كابتيون_TAG": "mkdocs_caption.image.IMG_CAPTION_TAG",
    "مكدوكس_كابتيون_يماج_TYPE_تشيكينج": "mkdocs_caption.image.TYPE_CHECKING",
}

IMPORT_MODULES = ['mkdocs_caption', 'mkdocs_caption.config', 'mkdocs_caption.custom', 'mkdocs_caption.helper', 'mkdocs_caption.image', 'mkdocs_caption.logger', 'mkdocs_caption.plugin', 'mkdocs_caption.post_processor', 'mkdocs_caption.table']
IMPORT_CHECK = r"(?<![\w.])(?:mkdocs_caption)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MKDOCS_CAPTION_HELP = [
    "# mkdocs_caption - مكتبة mkdocs_caption للغة APL",
]

_MKDOCS_CAPTION_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _mkdocs_caption_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MKDOCS_CAPTION_CONSTS:
        return MKDOCS_CAPTION_CONSTS[word]
    if word in MKDOCS_CAPTION_FUNCS:
        return MKDOCS_CAPTION_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MKDOCS_CAPTION_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MKDOCS_CAPTION_TOKEN.sub(_mkdocs_caption_replace, text)
