"""LLM factory: any OpenAI-compatible endpoint (Ollama by default) or Anthropic."""

from __future__ import annotations

from typing import Any

from voice_desk.config import Settings


def make_llm(s: Settings) -> Any:
    if s.llm_provider == "anthropic":
        from pipecat.services.anthropic.llm import AnthropicLLMService

        return AnthropicLLMService(
            api_key=s.anthropic_api_key,
            settings=AnthropicLLMService.Settings(
                model=s.llm_model, max_tokens=s.llm_max_tokens, temperature=s.llm_temperature
            ),
        )
    from pipecat.services.openai.llm import OpenAILLMService

    return OpenAILLMService(
        api_key=s.llm_api_key,
        base_url=s.llm_base_url,
        settings=OpenAILLMService.Settings(
            model=s.llm_model, max_tokens=s.llm_max_tokens, temperature=s.llm_temperature
        ),
    )
