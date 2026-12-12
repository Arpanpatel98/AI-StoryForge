"""Small, framework-independent helpers."""

from __future__ import annotations

import math
import random
import re
from typing import List

SURPRISE_KEYWORDS = [
    "lighthouse", "dragon", "time machine", "lost letter", "midnight train", "robot",
    "secret garden", "comet", "pirate map", "haunted library", "talking cat", "storm",
    "ancient coin", "floating city", "masquerade", "desert oasis", "mirror", "violin",
    "frozen kingdom", "detective", "moonlight", "carnival", "submarine", "wishing well",
    "forgotten song", "phoenix", "clockwork heart", "rainforest", "space station", "old bookshop",
]


def parse_keywords(raw: str) -> List[str]:
    """Split comma/newline separated text into unique, trimmed keywords (order kept)."""
    seen = set()
    result: List[str] = []
    for part in re.split(r"[,\n;]+", raw or ""):
        word = part.strip()
        if word and word.lower() not in seen:
            seen.add(word.lower())
            result.append(word)
    return result


def random_keywords(count: int = 4) -> str:
    """Pick random keywords for the 'Surprise me' button."""
    return ", ".join(random.sample(SURPRISE_KEYWORDS, k=count))


def word_count(text: str) -> int:
    return len(re.findall(r"\b\w+\b", text or ""))


def reading_time_minutes(text: str, wpm: int = 200) -> int:
    return max(1, math.ceil(word_count(text) / wpm))


def extract_title(markdown_text: str, fallback: str = "Untitled Story") -> str:
    """Return the first Markdown H1 (or first non-empty line) as the title."""
    for line in (markdown_text or "").splitlines():
        stripped = line.strip()
        if not stripped:
            continue
        return stripped.lstrip("#").strip().strip("*").strip() or fallback
    return fallback


def to_plain_text(markdown_text: str) -> str:
    """Remove the most common Markdown markers for a clean .txt export."""
    text = re.sub(r"^#+\s*", "", markdown_text or "", flags=re.MULTILINE)
    text = re.sub(r"(\*\*|__|\*|_)(.+?)\1", r"\2", text)
    return text.strip() + "\n"


def safe_filename(title: str, extension: str) -> str:
    slug = re.sub(r"[^a-zA-Z0-9]+", "_", title).strip("_").lower()[:60] or "story"
    return f"{slug}.{extension}"
