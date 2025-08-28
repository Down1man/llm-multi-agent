from typing import Any

class SynthesisAgent:
    def __init__(self, client):
        self.client = client

    async def synthesize(self, prompt: str) -> str:
        return await self.client.complete(prompt)
