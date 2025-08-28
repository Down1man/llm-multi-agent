from typing import List
from app.agents.retriever import RetrieverAgent
from app.agents.llm_agent import LLMAgent, MockLLMClient, OpenAIClient
from app.agents.synthesizer import SynthesisAgent
import asyncio
import os

class Orchestrator:
    def __init__(self, provider: str = "mock"):
        if provider == "openai":
            self.llm_client = OpenAIClient()
        else:
            self.llm_client = MockLLMClient()

        self.retriever = RetrieverAgent(docs_path="data/docs")
        self.llm_agent = LLMAgent(client=self.llm_client)
        self.synthesizer = SynthesisAgent(client=self.llm_client)

    async def run(self, query: str) -> dict:
        hits = self.retriever.search(query, top_k=3)

        async def analyze(hit):
            prompt = f"""You are an analyst. Given the query: '{query}' and the document excerpt:\n{hit}\nProvide a concise 3-line analysis."""
            return await self.llm_agent.analyze(prompt)

        analyses = await asyncio.gather(*(analyze(h) for h in hits))

        synthesis_prompt = f"""Synthesize the following analyses into a short report for the user:\n{analyses}\nKeep it under 150 words."""
        report = await self.synthesizer.synthesize(synthesis_prompt)

        return {
            "query": query,
            "hits": hits,
            "analyses": analyses,
            "report": report
        }
