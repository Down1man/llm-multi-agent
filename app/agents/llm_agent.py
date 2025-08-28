from __future__ import annotations
import asyncio
from typing import Protocol, Any
from dataclasses import dataclass

class LLMClientProtocol(Protocol):
    async def complete(self, prompt: str, timeout: int | None = None) -> str: ...

@dataclass
class MockLLMClient:
    async def complete(self, prompt: str, timeout: int | None = None) -> str:
        await asyncio.sleep(0.01)
        snippet = prompt[:120].replace('\n',' ')
        return f"MOCK_SUMMARY: {snippet}..."

class LLMAgent:
    def __init__(self, client: LLMClientProtocol):
        self.client = client

    async def analyze(self, prompt: str) -> str:
        return await self.client.complete(prompt)

# Optional OpenAI client (requires openai package and API key)
try:
    import openai
    class OpenAIClient:
        def __init__(self):
            import os
            self.api_key = os.getenv("OPENAI_API_KEY")
            if not self.api_key:
                raise RuntimeError("OPENAI_API_KEY not set")
            openai.api_key = self.api_key

        async def complete(self, prompt: str, timeout: int | None = None) -> str:
            def call():
                return openai.Completion.create(model="text-davinci-003", prompt=prompt, max_tokens=150)
            resp = await asyncio.to_thread(call)
            return resp.choices[0].text.strip()
except Exception:
    class OpenAIClient:
        def __init__(self):
            raise RuntimeError("OpenAI client not available (install openai and set OPENAI_API_KEY)")
