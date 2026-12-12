"""Builds the system instruction and user prompt sent to Gemini."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import List

# Length options shown in the UI -> word target sent to Gemini.
LENGTH_GUIDE = {
    "Short": "about 200 words",
    "Medium": "about 400 words",
    "Long": "about 700 words",
}
DEFAULT_LENGTH = "Medium"


@dataclass
class StoryRequest:
    """Everything the user chose in the UI (with student-friendly defaults)."""

    story_type: str
    keywords: List[str] = field(default_factory=list)
    length: str = DEFAULT_LENGTH
    language: str = "English"
    characters: List[str] = field(default_factory=list)
    include_moral: bool = True
    audience: str = "school students aged 8 to 14"
    tone: str = "fun, warm and engaging"
    temperature: float = 0.9


SYSTEM_INSTRUCTION = """You are StoryForge, a friendly storyteller who writes for school students.
Write original, imaginative stories with a clear beginning, middle and end.
Rules:
- Start with a creative title on the first line formatted as a Markdown H1 (# Title).
- Then write the story in short Markdown paragraphs. Do not add any preface or commentary.
- You MUST use EVERY keyword exactly as written (the full phrase, word for word) at least once.
- Use simple, clear vocabulary that students can enjoy reading aloud.
- Keep everything positive and age-appropriate: no violence, scary gore, romance or bad language.
"""


def build_user_prompt(req: StoryRequest) -> str:
    """Turn a StoryRequest into a clear, structured prompt."""
    lines = [
        "Write a story with the following details:",
        f"- Story type: {req.story_type}",
        (f"- Keywords (each one MUST appear word for word in the story): {', '.join(repr(k) for k in req.keywords)}"
         if req.keywords else "- Keywords: none (be creative)"),
        f"- Readers: {req.audience}",
        f"- Tone: {req.tone}",
        f"- Length: {LENGTH_GUIDE.get(req.length, LENGTH_GUIDE[DEFAULT_LENGTH])}",
        f"- Language: write the entire story (including the title) in {req.language}",
        "- Include a little dialogue between characters.",
    ]
    if req.characters:
        lines.append(f"- Characters (use all of them, the first one is the main character): {', '.join(req.characters)}")
    if req.include_moral:
        lines.append("- Finish with a short line starting with '**Moral:**' that states the lesson.")
    return "\n".join(lines)
