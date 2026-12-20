"""Unicode-aware slug generation."""

import unicodedata


def slugify(text: str) -> str:
    """Return a lowercase, hyphen-separated slug of ``text``.

    Unicode letters and digits (and combining marks) are kept; every run of
    other characters becomes a single hyphen, with no leading/trailing hyphens.
    """
    parts: list[str] = []
    pending_sep = False
    for ch in text.lower():
        if ch.isalnum() or unicodedata.category(ch).startswith("M"):
            if pending_sep and parts:
                parts.append("-")
            pending_sep = False
            parts.append(ch)
        else:
            pending_sep = True
    return "".join(parts)
