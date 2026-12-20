import re


_CODE_BLOCK_PATTERN = re.compile(r"```.*?```", re.DOTALL)
_INLINE_CODE_PATTERN = re.compile(r"`([^`]+)`")
_IMAGE_PATTERN = re.compile(r"!\[([^\]]*)\]\([^)]+\)")
_LINK_PATTERN = re.compile(r"\[([^\]]+)\]\([^)]+\)")
_HTML_TAG_PATTERN = re.compile(r"<[^>]+>")
_HEADING_PATTERN = re.compile(r"(?m)^\s{0,3}#{1,6}\s*")
_BLOCKQUOTE_PATTERN = re.compile(r"(?m)^\s*>\s?")
_LIST_PATTERN = re.compile(r"(?m)^\s*([-*+]|\d+\.)\s+")
_BOLD_PATTERN = re.compile(r"(\*\*|__)(.*?)\1", re.DOTALL)
_ITALIC_PATTERN = re.compile(r"(\*|_)([^\s][^*_]*?[^\s]|[^\s])\1", re.DOTALL)
_MULTISPACE_PATTERN = re.compile(r"[ \t]+")
_BLANKLINE_PATTERN = re.compile(r"\n{3,}")


def sanitize_text_for_tts(text):
    value = text or ""
    value = value.replace("\r\n", "\n").replace("\r", "\n")
    value = _CODE_BLOCK_PATTERN.sub(" ", value)
    value = _IMAGE_PATTERN.sub(r"\1", value)
    value = _LINK_PATTERN.sub(r"\1", value)
    value = _INLINE_CODE_PATTERN.sub(r"\1", value)
    value = _HTML_TAG_PATTERN.sub(" ", value)
    value = _HEADING_PATTERN.sub("", value)
    value = _BLOCKQUOTE_PATTERN.sub("", value)
    value = _LIST_PATTERN.sub("", value)
    value = _BOLD_PATTERN.sub(r"\2", value)
    value = _ITALIC_PATTERN.sub(r"\2", value)
    value = value.replace("`", " ")
    value = _MULTISPACE_PATTERN.sub(" ", value)
    value = re.sub(r" *\n *", "\n", value)
    value = _BLANKLINE_PATTERN.sub("\n\n", value)
    return value.strip()
