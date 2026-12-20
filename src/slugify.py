"""Unicode-aware URL slug generation."""

import re
import unicodedata

_SEPARATOR_RE = re.compile(r"[\W_]+")


def slugify(text: str) -> str:
    """Convert text into a lowercase, hyphen-separated Unicode slug.

    Preserves Unicode letters and digits (after NFC normalization), replaces
    runs of other characters with a single hyphen, and strips edge hyphens.
    """
    normalized = unicodedata.normalize("NFC", text.lower())
    return _SEPARATOR_RE.sub("-", normalized).strip("-")
