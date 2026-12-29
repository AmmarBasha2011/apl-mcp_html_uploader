"""مولّد تلقائياً — مكتبة mcp_html_uploader لـ APL.

مكتبة mcp_html_uploader للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية mcp_html_uploader، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MCP_HTML_UPLOADER_FUNCS = {
    "مكتبة_سيرفير_إنشاء_اند_وبلود_هتمل": "mcp_html_uploader.server.create_and_upload_html",
    "مكتبة_سيرفير_إنشاء_هتمل_ملف": "mcp_html_uploader.server.create_html_file",
    "مكتبة_سيرفير_استدعاء_تول": "mcp_html_uploader.server.call_tool",
    "مكتبة_سيرفير_اسينك_مين": "mcp_html_uploader.server.async_main",
    "مكتبة_سيرفير_حمّل_وس_إعداد": "mcp_html_uploader.server.load_oss_config",
    "مكتبة_سيرفير_قائمة_تولس": "mcp_html_uploader.server.list_tools",
    "مكتبة_سيرفير_مين": "mcp_html_uploader.server.main",
    "مكتبة_سيرفير_وبلود_ملف": "mcp_html_uploader.server.upload_file",
}

MCP_HTML_UPLOADER_CONSTS = {
    "مكتبة_سيرفير_OSS_إعداد": "mcp_html_uploader.server.OSS_CONFIG",
    "مكتبة_سيرفير_OSS_بوكيت": "mcp_html_uploader.server.OSS_BUCKET",
}

IMPORT_MODULES = ['mcp_html_uploader', 'mcp_html_uploader.server']
IMPORT_CHECK = r"(?<![\w.])(?:mcp_html_uploader)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MCP_HTML_UPLOADER_HELP = [
    "# mcp_html_uploader - مكتبة mcp_html_uploader للغة APL",
]

_MCP_HTML_UPLOADER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _mcp_html_uploader_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MCP_HTML_UPLOADER_CONSTS:
        return MCP_HTML_UPLOADER_CONSTS[word]
    if word in MCP_HTML_UPLOADER_FUNCS:
        return MCP_HTML_UPLOADER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MCP_HTML_UPLOADER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MCP_HTML_UPLOADER_TOKEN.sub(_mcp_html_uploader_replace, text)
