import re
from typing import Dict, Pattern
from shoeshine.models import Replacement
from shoeshine.config import Config


def get_pattern(replacements):
    if not replacements:
        return None
    return re.compile("|".join(re.escape(r.key) for r in replacements))


def process_text(text: str, config: Config) -> str:
    # NOTE: Yes, regex would be more performant, but this is readable and LLM output is slow anyway.
    for r in config.replacements:
        text = text.replace(r.key, r.value)
    if config.options.get("strip_trailing_whitespace", True):
        text = text.rstrip() + "\n"
    if config.options.get("ascii_only", False):
        text = text.encode("ascii", errors="replace").decode("ascii")
    return text
