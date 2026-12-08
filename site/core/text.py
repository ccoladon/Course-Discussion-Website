"""Small, shared helpers: text sanitising and code normalisation."""

from __future__ import annotations

import re

import bleach

MAX_BODY_LENGTH = 10_000


def sanitize_markdown(text: str) -> str:
    """Escape raw HTML while leaving Markdown/LaTeX syntax intact.

    The client renders Markdown + KaTeX from this source, so the server's job
    is only to neutralise HTML injection. ``strip=False`` means tags are
    escaped (``<b>`` -> ``&lt;b&gt;``) rather than silently removed.
    """
    cleaned = bleach.clean(text, tags=[], attributes={}, protocols=[], strip=False)
    return cleaned.replace("\r\n", "\n").strip()


_SPAM_LINK_RE = re.compile(r"https?://", re.IGNORECASE)

MAX_LINKS_PER_MESSAGE = 3
SHOUT_MIN_LETTERS = 24
SHOUT_UPPER_RATIO = 0.8


def looks_like_spam(text: str) -> bool:
    """Cheap content heuristics for link spam and shouting.

    Deliberately conservative: this is a course chat, so a study-resources
    post carrying a handful of links must still get through, and short
    all-caps strings such as ``CS 101`` or ``FINAL`` must not trip the
    shouting check.
    """
    if len(_SPAM_LINK_RE.findall(text)) > MAX_LINK_PER_MESSAGE:
        return True

    letters = [char for char in text if char.isalpha()]
    if len(letters) >= SHOUT_MIN_LETTERS:
        upper = sum(1 for char in letters if char.isupper())
        if upper / len(letters) >= SHOUT_UPPER_RATIO:
            return True

    return False


_COURSE_CODE_RE = re.compile(r"^([A-Za-z]+)\s*[-_]?\s*(\d{1,4}[A-Za-z]*)$")


def normalize_course_code(raw: str) -> str:
    """``cs101`` / ``CS-101`` / ``Comp Sci 101`` -> ``CS 101``."""
    text = " ".join(raw.split()).upper()
    match = _COURSE_CODE_RE.match(text)
    if match:
        return f"{match.group(1)} {match.group(2)}"
    return text
