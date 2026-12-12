"""Business logic: validate a StoryRequest and generate a story via Gemini."""

from __future__ import annotations

from typing import Iterator, List, Optional, Tuple

from backend.config import get_settings
from backend.llm_client import GeminiClient, LLMError
from backend.prompt_builder import SYSTEM_INSTRUCTION, StoryRequest, build_user_prompt

MAX_KEYWORDS = 12
MAX_CHARACTERS = 6

_client_cache: Optional[Tuple[Tuple[str, str], GeminiClient]] = None


def _get_client() -> GeminiClient:
    """Reuse one client per (api_key, model) pair."""
    global _client_cache
    settings = get_settings()
    if not settings.has_valid_api_key:
        raise LLMError("No valid GEMINI_API_KEY found. Open the .env file and paste your Gemini API key.")
    cache_key = (settings.gemini_api_key, settings.gemini_model)
    if _client_cache is None or _client_cache[0] != cache_key:
        _client_cache = (cache_key, GeminiClient(settings.gemini_api_key, settings.gemini_model))
    return _client_cache[1]


def validate_request(req: StoryRequest) -> List[str]:
    """Return a list of human-readable validation errors (empty if valid)."""
    problems: List[str] = []
    if not req.story_type.strip():
        problems.append("Please choose a story type, or describe your own when selecting 'Other'.")
    if len(req.keywords) > MAX_KEYWORDS:
        problems.append(f"Please use at most {MAX_KEYWORDS} keywords.")
    if len(req.characters) > MAX_CHARACTERS:
        problems.append(f"Please add at most {MAX_CHARACTERS} characters.")
    if any(len(c) > 60 for c in req.characters):
        problems.append("Each character description should be under 60 characters.")
    return problems


def generate_story_stream(req: StoryRequest) -> Iterator[str]:
    """Stream story text chunks for the given request."""
    settings = get_settings()
    client = _get_client()
    yield from client.stream(
        prompt=build_user_prompt(req),
        system_instruction=SYSTEM_INSTRUCTION,
        temperature=req.temperature,
        max_output_tokens=settings.max_output_tokens,
    )


def generate_story(req: StoryRequest) -> str:
    """Generate the whole story at once (handy for scripts/tests)."""
    return "".join(generate_story_stream(req))
