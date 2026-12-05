"""LLM factory: any OpenAI-compatible endpoint (Ollama by default) or Anthropic."""

from __future__ import annotations

from typing import Any

from pipecat.services.openai.llm import OpenAILLMService

from voice_desk import ratelimit
from voice_desk.config import Settings


class RetryingOpenAILLMService(OpenAILLMService):
    """OpenAI-compatible service that retries 429s with the provider's back-off hint and
    records each one, so rate-limit waits show up in the latency data instead of hiding."""

    def create_client(self, api_key: str | None = None, base_url: str | None = None,
                      organization: str | None = None, project: str | None = None,
                      default_headers: Any = None, **kwargs: Any) -> Any:
        from openai import AsyncOpenAI, DefaultAsyncHttpxClient

        return AsyncOpenAI(
            api_key=api_key, base_url=base_url, organization=organization, project=project,
            default_headers=default_headers, max_retries=8,
            http_client=DefaultAsyncHttpxClient(event_hooks={"response": [ratelimit.on_response]}),
        )


def make_llm(s: Settings) -> Any:
    if s.llm_provider == "anthropic":
        from pipecat.services.anthropic.llm import AnthropicLLMService

        return AnthropicLLMService(
            api_key=s.anthropic_api_key,
            settings=AnthropicLLMService.Settings(
                model=s.llm_model, max_tokens=s.llm_max_tokens, temperature=s.llm_temperature
            ),
        )
    return RetryingOpenAILLMService(
        api_key=s.llm_api_key,
        base_url=s.llm_base_url,
        settings=OpenAILLMService.Settings(
            model=s.llm_model, max_tokens=s.llm_max_tokens, temperature=s.llm_temperature,
            extra=dict(s.llm_extra),
        ),
    )
