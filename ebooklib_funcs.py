"""مولّد تلقائياً — مكتبة ebooklib لـ APL.

الكتب الإلكترونية EPUB.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية ebooklib، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

EBOOKLIB_FUNCS = {
    "إيبوك_ليب_بلوجينس_أساس_أساس_بلوجين": "ebooklib.plugins.base.BasePlugin",
    "إيبوك_ليب_بلوجينس_أساس_أساس_بلوجين_بعد_اقرأ": "ebooklib.plugins.base.BasePlugin.after_read",
    "إيبوك_ليب_بلوجينس_أساس_أساس_بلوجين_بعد_اكتب": "ebooklib.plugins.base.BasePlugin.after_write",
    "إيبوك_ليب_بلوجينس_أساس_أساس_بلوجين_عنصر_بعد_اقرأ": "ebooklib.plugins.base.BasePlugin.item_after_read",
    "إيبوك_ليب_بلوجينس_أساس_أساس_بلوجين_عنصر_قبل_اكتب": "ebooklib.plugins.base.BasePlugin.item_before_write",
    "إيبوك_ليب_بلوجينس_أساس_أساس_بلوجين_قبل_اقرأ": "ebooklib.plugins.base.BasePlugin.before_read",
    "إيبوك_ليب_بلوجينس_أساس_أساس_بلوجين_قبل_اكتب": "ebooklib.plugins.base.BasePlugin.before_write",
    "إيبوك_ليب_بلوجينس_أساس_أساس_بلوجين_هتمل_بعد_اقرأ": "ebooklib.plugins.base.BasePlugin.html_after_read",
    "إيبوك_ليب_بلوجينس_أساس_أساس_بلوجين_هتمل_قبل_اكتب": "ebooklib.plugins.base.BasePlugin.html_before_write",
    "إيبوك_ليب_بلوجينس_بوكتيب_بوكتيب_فوتنوتيس": "ebooklib.plugins.booktype.BooktypeFootnotes",
    "إيبوك_ليب_بلوجينس_بوكتيب_بوكتيب_فوتنوتيس_هتمل_قبل_اكتب": "ebooklib.plugins.booktype.BooktypeFootnotes.html_before_write",
    "إيبوك_ليب_بلوجينس_بوكتيب_بوكتيب_لينكس": "ebooklib.plugins.booktype.BooktypeLinks",
    "إيبوك_ليب_بلوجينس_بوكتيب_بوكتيب_لينكس_هتمل_قبل_اكتب": "ebooklib.plugins.booktype.BooktypeLinks.html_before_write",
    "إيبوك_ليب_بلوجينس_تيديهتمل_تيدي_بلوجين": "ebooklib.plugins.tidyhtml.TidyPlugin",
    "إيبوك_ليب_بلوجينس_تيديهتمل_تيدي_بلوجين_هتمل_بعد_اقرأ": "ebooklib.plugins.tidyhtml.TidyPlugin.html_after_read",
    "إيبوك_ليب_بلوجينس_تيديهتمل_تيدي_بلوجين_هتمل_قبل_اكتب": "ebooklib.plugins.tidyhtml.TidyPlugin.html_before_write",
    "إيبوك_ليب_بلوجينس_تيديهتمل_تيدي_كلينوب": "ebooklib.plugins.tidyhtml.tidy_cleanup",
    "إيبوك_ليب_بلوجينس_ساورسيكود_ساورك_هيغليغتير": "ebooklib.plugins.sourcecode.SourceHighlighter",
    "إيبوك_ليب_بلوجينس_ساورسيكود_ساورك_هيغليغتير_هتمل_قبل_اكتب": "ebooklib.plugins.sourcecode.SourceHighlighter.html_before_write",
    "إيبوك_ليب_بلوجينس_ستاندارد_سينتاكس_بلوجين": "ebooklib.plugins.standard.SyntaxPlugin",
    "إيبوك_ليب_بلوجينس_ستاندارد_سينتاكس_بلوجين_هتمل_قبل_اكتب": "ebooklib.plugins.standard.SyntaxPlugin.html_before_write",
    "إيبوك_ليب_بلوجينس_ستاندارد_ليف_فقط": "ebooklib.plugins.standard.leave_only",
    "إيبوك_ليب_بوك_يبوب_بوك": "ebooklib.book.EpubBook",
    "إيبوك_ليب_بوك_يبوب_بوك_أضف_اوثور": "ebooklib.book.EpubBook.add_author",
    "إيبوك_ليب_بوك_يبوب_بوك_أضف_بريفيكس": "ebooklib.book.EpubBook.add_prefix",
    "إيبوك_ليب_بوك_يبوب_بوك_أضف_عنصر": "ebooklib.book.EpubBook.add_item",
    "إيبوك_ليب_بوك_يبوب_بوك_أضف_ميتاداتا": "ebooklib.book.EpubBook.add_metadata",
    "إيبوك_ليب_بوك_يبوب_بوك_جلب_تيمبلات": "ebooklib.book.EpubBook.get_template",
    "إيبوك_ليب_بوك_يبوب_بوك_جلب_عناصر": "ebooklib.book.EpubBook.get_items",
    "إيبوك_ليب_بوك_يبوب_بوك_جلب_عناصر_من_ميديا_نوع": "ebooklib.book.EpubBook.get_items_of_media_type",
    "إيبوك_ليب_بوك_يبوب_بوك_جلب_عناصر_من_نوع": "ebooklib.book.EpubBook.get_items_of_type",
    "إيبوك_ليب_بوك_يبوب_بوك_جلب_عنصر_ويث_هريف": "ebooklib.book.EpubBook.get_item_with_href",
    "إيبوك_ليب_بوك_يبوب_بوك_جلب_عنصر_ويث_يد": "ebooklib.book.EpubBook.get_item_with_id",
    "إيبوك_ليب_بوك_يبوب_بوك_جلب_ميتاداتا": "ebooklib.book.EpubBook.get_metadata",
    "إيبوك_ليب_بوك_يبوب_بوك_ريسيت": "ebooklib.book.EpubBook.reset",
    "إيبوك_ليب_بوك_يبوب_بوك_ضبط_تيتل": "ebooklib.book.EpubBook.set_title",
    "إيبوك_ليب_بوك_يبوب_بوك_ضبط_تيمبلات": "ebooklib.book.EpubBook.set_template",
    "إيبوك_ليب_بوك_يبوب_بوك_ضبط_ديريكتيون": "ebooklib.book.EpubBook.set_direction",
    "إيبوك_ليب_بوك_يبوب_بوك_ضبط_فريد_ميتاداتا": "ebooklib.book.EpubBook.set_unique_metadata",
    "إيبوك_ليب_بوك_يبوب_بوك_ضبط_كوفير": "ebooklib.book.EpubBook.set_cover",
    "إيبوك_ليب_بوك_يبوب_بوك_ضبط_لانجواج": "ebooklib.book.EpubBook.set_language",
    "إيبوك_ليب_بوك_يبوب_بوك_ضبط_يدينتيفير": "ebooklib.book.EpubBook.set_identifier",
    "إيبوك_ليب_توك_سيكتيون": "ebooklib.toc.Section",
    "إيبوك_ليب_توك_لينك": "ebooklib.toc.Link",
    "إيبوك_ليب_ريدير_اقرأ_يبوب": "ebooklib.reader.read_epub",
    "إيبوك_ليب_ريدير_يبوب_ريدير": "ebooklib.reader.EpubReader",
    "إيبوك_ليب_ريدير_يبوب_ريدير_اقرأ_ملف": "ebooklib.reader.EpubReader.read_file",
    "إيبوك_ليب_ريدير_يبوب_ريدير_بروسيس": "ebooklib.reader.EpubReader.process",
    "إيبوك_ليب_ريدير_يبوب_ريدير_حمّل": "ebooklib.reader.EpubReader.load",
    "إيبوك_ليب_عناصر_يبوب_SMIL": "ebooklib.items.EpubSMIL",
    "إيبوك_ليب_عناصر_يبوب_SMIL_جلب_نوع": "ebooklib.items.EpubSMIL.get_type",
    "إيبوك_ليب_عناصر_يبوب_عنصر": "ebooklib.items.EpubItem",
    "إيبوك_ليب_عناصر_يبوب_عنصر_جلب_اسم": "ebooklib.items.EpubItem.get_name",
    "إيبوك_ليب_عناصر_يبوب_عنصر_جلب_كونتينت": "ebooklib.items.EpubItem.get_content",
    "إيبوك_ليب_عناصر_يبوب_عنصر_جلب_نوع": "ebooklib.items.EpubItem.get_type",
    "إيبوك_ليب_عناصر_يبوب_عنصر_جلب_يد": "ebooklib.items.EpubItem.get_id",
    "إيبوك_ليب_عناصر_يبوب_عنصر_ضبط_كونتينت": "ebooklib.items.EpubItem.set_content",
    "إيبوك_ليب_عناصر_يبوب_كوفير": "ebooklib.items.EpubCover",
    "إيبوك_ليب_عناصر_يبوب_كوفير_جلب_نوع": "ebooklib.items.EpubCover.get_type",
    "إيبوك_ليب_عناصر_يبوب_كوفير_هتمل": "ebooklib.items.EpubCoverHtml",
    "إيبوك_ليب_عناصر_يبوب_كوفير_هتمل_جلب_كونتينت": "ebooklib.items.EpubCoverHtml.get_content",
    "إيبوك_ليب_عناصر_يبوب_كوفير_هتمل_يس_تشابتير": "ebooklib.items.EpubCoverHtml.is_chapter",
    "إيبوك_ليب_عناصر_يبوب_ناف": "ebooklib.items.EpubNav",
    "إيبوك_ليب_عناصر_يبوب_ناف_يس_تشابتير": "ebooklib.items.EpubNav.is_chapter",
    "إيبوك_ليب_عناصر_يبوب_نكس": "ebooklib.items.EpubNcx",
    "إيبوك_ليب_عناصر_يبوب_هتمل": "ebooklib.items.EpubHtml",
    "إيبوك_ليب_عناصر_يبوب_هتمل_أضف_عنصر": "ebooklib.items.EpubHtml.add_item",
    "إيبوك_ليب_عناصر_يبوب_هتمل_أضف_لينك": "ebooklib.items.EpubHtml.add_link",
    "إيبوك_ليب_عناصر_يبوب_هتمل_أضف_ميتا": "ebooklib.items.EpubHtml.add_meta",
    "إيبوك_ليب_عناصر_يبوب_هتمل_جلب_بودي_كونتينت": "ebooklib.items.EpubHtml.get_body_content",
    "إيبوك_ليب_عناصر_يبوب_هتمل_جلب_كونتينت": "ebooklib.items.EpubHtml.get_content",
    "إيبوك_ليب_عناصر_يبوب_هتمل_جلب_لانجواج": "ebooklib.items.EpubHtml.get_language",
    "إيبوك_ليب_عناصر_يبوب_هتمل_جلب_لينكس": "ebooklib.items.EpubHtml.get_links",
    "إيبوك_ليب_عناصر_يبوب_هتمل_جلب_لينكس_من_نوع": "ebooklib.items.EpubHtml.get_links_of_type",
    "إيبوك_ليب_عناصر_يبوب_هتمل_جلب_ميتاس": "ebooklib.items.EpubHtml.get_metas",
    "إيبوك_ليب_عناصر_يبوب_هتمل_جلب_نوع": "ebooklib.items.EpubHtml.get_type",
    "إيبوك_ليب_عناصر_يبوب_هتمل_ضبط_لانجواج": "ebooklib.items.EpubHtml.set_language",
    "إيبوك_ليب_عناصر_يبوب_هتمل_يس_تشابتير": "ebooklib.items.EpubHtml.is_chapter",
    "إيبوك_ليب_عناصر_يبوب_يماج": "ebooklib.items.EpubImage",
    "إيبوك_ليب_عناصر_يبوب_يماج_جلب_نوع": "ebooklib.items.EpubImage.get_type",
    "إيبوك_ليب_وتيلس_إنشاء_باجيبريك": "ebooklib.utils.create_pagebreak",
    "إيبوك_ليب_وتيلس_بارس_نص": "ebooklib.utils.parse_string",
    "إيبوك_ليب_وتيلس_بارس_هتمل_نص": "ebooklib.utils.parse_html_string",
    "إيبوك_ليب_وتيلس_جلب_باجيس": "ebooklib.utils.get_pages",
    "إيبوك_ليب_وتيلس_جلب_باجيس_فور_عناصر": "ebooklib.utils.get_pages_for_items",
    "إيبوك_ليب_وتيلس_جلب_هيديرس": "ebooklib.utils.get_headers",
    "إيبوك_ليب_وتيلس_جويس_نوع": "ebooklib.utils.guess_type",
    "إيبوك_ليب_وتيلس_ديبوج": "ebooklib.utils.debug",
    "إيبوك_ليب_وتيلس_ديريكتوري": "ebooklib.utils.Directory",
    "إيبوك_ليب_وتيلس_ديريكتوري_أغلق": "ebooklib.utils.Directory.close",
    "إيبوك_ليب_وتيلس_ديريكتوري_اقرأ": "ebooklib.utils.Directory.read",
    "إيبوك_ليب_وريتير_اكتب_يبوب": "ebooklib.writer.write_epub",
    "إيبوك_ليب_وريتير_يبوب_وريتير": "ebooklib.writer.EpubWriter",
    "إيبوك_ليب_وريتير_يبوب_وريتير_اكتب": "ebooklib.writer.EpubWriter.write",
    "إيبوك_ليب_وريتير_يبوب_وريتير_بروسيس": "ebooklib.writer.EpubWriter.process",
    "إيبوك_ليب_وريتير_يبوب_وريتير_تاريخ_ووقت_إلى_زيبينفو_تاريخ_ووقت": "ebooklib.writer.EpubWriter.datetime_to_zipinfo_datetime",
    "إيبوك_ليب_وريتير_يبوب_وريتير_جلب_افتراضي_خيارات": "ebooklib.writer.EpubWriter.get_default_options",
    "إيبوك_ليب_وريتير_يبوب_وريتير_زيبينفو": "ebooklib.writer.EpubWriter.zipinfo",
    "إيبوك_ليب_يكسيبتيونس_يبوب_استثناء": "ebooklib.exceptions.EpubException",
}

EBOOKLIB_CONSTS = {
    "إيبوك_ليب_ITEM_AUDIO": "ebooklib.ITEM_AUDIO",
    "إيبوك_ليب_ITEM_COVER": "ebooklib.ITEM_COVER",
    "إيبوك_ليب_ITEM_FONT": "ebooklib.ITEM_FONT",
    "إيبوك_ليب_ITEM_IMAGE": "ebooklib.ITEM_IMAGE",
    "إيبوك_ليب_ITEM_SMIL": "ebooklib.ITEM_SMIL",
    "إيبوك_ليب_ITEM_STYLE": "ebooklib.ITEM_STYLE",
    "إيبوك_ليب_ITEM_VIDEO": "ebooklib.ITEM_VIDEO",
    "إيبوك_ليب_ITEM_دوكومينت": "ebooklib.ITEM_DOCUMENT",
    "إيبوك_ليب_ITEM_سكريبت": "ebooklib.ITEM_SCRIPT",
    "إيبوك_ليب_ITEM_فيكتور": "ebooklib.ITEM_VECTOR",
    "إيبوك_ليب_ITEM_نافيجاتيون": "ebooklib.ITEM_NAVIGATION",
    "إيبوك_ليب_ITEM_ونكنون": "ebooklib.ITEM_UNKNOWN",
    "إيبوك_ليب_بلوجينس_بوكتيب_بوكتيب_فوتنوتيس_NAME": "ebooklib.plugins.booktype.BooktypeFootnotes.NAME",
    "إيبوك_ليب_بلوجينس_بوكتيب_بوكتيب_لينكس_NAME": "ebooklib.plugins.booktype.BooktypeLinks.NAME",
    "إيبوك_ليب_بلوجينس_تيديهتمل_تيدي_بلوجين_NAME": "ebooklib.plugins.tidyhtml.TidyPlugin.NAME",
    "إيبوك_ليب_بلوجينس_ستاندارد_سينتاكس_بلوجين_NAME": "ebooklib.plugins.standard.SyntaxPlugin.NAME",
    "إيبوك_ليب_بوك_COVER_XML": "ebooklib.book.COVER_XML",
    "إيبوك_ليب_بوك_NAV_XML": "ebooklib.book.NAV_XML",
    "إيبوك_ليب_بوك_NCX_XML": "ebooklib.book.NCX_XML",
    "إيبوك_ليب_بوك_تشابتير_XML": "ebooklib.book.CHAPTER_XML",
    "إيبوك_ليب_عناصر_TYPE_تشيكينج": "ebooklib.items.TYPE_CHECKING",
    "إيبوك_ليب_كونستس_COVER_XML": "ebooklib.consts.COVER_XML",
    "إيبوك_ليب_كونستس_NAV_XML": "ebooklib.consts.NAV_XML",
    "إيبوك_ليب_كونستس_NCX_XML": "ebooklib.consts.NCX_XML",
    "إيبوك_ليب_كونستس_تشابتير_XML": "ebooklib.consts.CHAPTER_XML",
    "إيبوك_ليب_كونستس_كونتينير_PATH": "ebooklib.consts.CONTAINER_PATH",
    "إيبوك_ليب_كونستس_كونتينير_XML": "ebooklib.consts.CONTAINER_XML",
    "إيبوك_ليب_وريتير_كونتينير_PATH": "ebooklib.writer.CONTAINER_PATH",
    "إيبوك_ليب_وريتير_كونتينير_XML": "ebooklib.writer.CONTAINER_XML",
    "إيبوك_ليب_يبوب_COVER_XML": "ebooklib.epub.COVER_XML",
    "إيبوك_ليب_يبوب_NAV_XML": "ebooklib.epub.NAV_XML",
    "إيبوك_ليب_يبوب_NCX_XML": "ebooklib.epub.NCX_XML",
    "إيبوك_ليب_يبوب_تشابتير_XML": "ebooklib.epub.CHAPTER_XML",
    "إيبوك_ليب_يبوب_كونتينير_PATH": "ebooklib.epub.CONTAINER_PATH",
    "إيبوك_ليب_يبوب_كونتينير_XML": "ebooklib.epub.CONTAINER_XML",
}

IMPORT_MODULES = ['ebooklib', 'ebooklib.book', 'ebooklib.consts', 'ebooklib.epub', 'ebooklib.exceptions', 'ebooklib.items', 'ebooklib.plugins.base', 'ebooklib.plugins.booktype', 'ebooklib.plugins.sourcecode', 'ebooklib.plugins.standard', 'ebooklib.plugins.tidyhtml', 'ebooklib.reader', 'ebooklib.toc', 'ebooklib.utils', 'ebooklib.writer']
IMPORT_CHECK = r"(?<![\w.])(?:ebooklib)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

EBOOKLIB_HELP = [
    "# ebooklib - الكتب الإلكترونية EPUB",
]

_EBOOKLIB_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _ebooklib_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in EBOOKLIB_CONSTS:
        return EBOOKLIB_CONSTS[word]
    if word in EBOOKLIB_FUNCS:
        return EBOOKLIB_FUNCS[word] + (open_paren or "")
    return match.group(0)


def EBOOKLIB_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _EBOOKLIB_TOKEN.sub(_ebooklib_replace, text)
