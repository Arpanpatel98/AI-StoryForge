"""Thin wrapper around the Google Gemini SDK (google-genai)."""

from __future__ import annotations

import re
from typing import Iterator

from google import genai
from google.genai import errors, types


class LLMError(RuntimeError):
    """Raised with a user-friendly message when the LLM call fails."""


def _friendly_message(exc: Exception) -> str:
    text = str(exc)
    lowered = text.lower()
    if "api key" in lowered or "api_key_invalid" in lowered or "permission" in lowered:
        return "Gemini rejected the API key. Check GEMINI_API_KEY in your .env file."
    if "quota" in lowered or "resource_exhausted" in lowered or "429" in lowered:
        return "Gemini quota / rate limit reached. Wait a moment and try again."
    if ("not_found" in lowered or "not found" in lowered or "404" in lowered or "no longer available" in lowered) \
            and "model" in lowered:
        suggestion = re.search(r"use (?:models/)?([\w.\-]+)", text)
        hint = f" Gemini suggests: set GEMINI_MODEL={suggestion.group(1)} in .env." if suggestion else ""
        return f"The model in GEMINI_MODEL is not available for your API key.{hint}"
    if "safety" in lowered or "blocked" in lowered:
        return "Gemini blocked this request for safety reasons. Try different keywords."
    return f"Gemini request failed: {text}"


class GeminiClient:
    """Generates text with Gemini, either streamed or in one shot."""

    def __init__(self, api_key: str, model: str) -> None:
        if not api_key:
            raise LLMError("GEMINI_API_KEY is missing. Add it to the .env file.")
        self.model = model
        self._client = genai.Client(api_key=api_key)

    @staticmethod
    def _config(system_instruction: str, temperature: float, max_output_tokens: int) -> types.GenerateContentConfig:
        return types.GenerateContentConfig(
            system_instruction=system_instruction,
            temperature=temperature,
            max_output_tokens=max_output_tokens,
        )

    def stream(
        self,
        prompt: str,
        system_instruction: str,
        temperature: float = 0.9,
        max_output_tokens: int = 8192,
    ) -> Iterator[str]:
        """Yield text chunks as Gemini produces them."""
        try:
            response = self._client.models.generate_content_stream(
                model=self.model,
                contents=prompt,
                config=self._config(system_instruction, temperature, max_output_tokens),
            )
            produced = False
            for chunk in response:
                if chunk.text:
                    produced = True
                    yield chunk.text
            if not produced:
                raise LLMError("Gemini returned an empty response (possibly blocked by safety filters). Try again.")
        except LLMError:
            raise
        except errors.APIError as exc:
            raise LLMError(_friendly_message(exc)) from exc
        except Exception as exc:  # network errors, SDK errors, etc.
            raise LLMError(_friendly_message(exc)) from exc

    def generate(
        self,
        prompt: str,
        system_instruction: str,
        temperature: float = 0.9,
        max_output_tokens: int = 8192,
    ) -> str:
        """Return the full response text in one call."""
        return "".join(self.stream(prompt, system_instruction, temperature, max_output_tokens))
