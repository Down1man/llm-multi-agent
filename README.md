# LLM Multi-Agent Full

A lightweight multi-agent framework demo for LLM-based orchestration.  
This scaffold demonstrates engineering practices for building LLM-driven multi-agent systems (MAS):

- Orchestrator that runs RetrieverAgent -> LLMAgent -> SynthesisAgent
- Pluggable LLM client interface with MockLLM for offline testing and a placeholder OpenAI client
- Local knowledge base (`data/docs/`) used by RetrieverAgent
- FastAPI server exposing `/run_task` to run a multi-agent "research" task
- Tests that use MockLLM to verify orchestration and outputs

Run locally (mock mode):
```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
export LLM_PROVIDER=mock
uvicorn app.main:app --reload
curl -X POST http://127.0.0.1:8000/run_task -H "Content-Type: application/json" -d '{"query":"deployment CI/CD"}'
```

To use OpenAI (optional):
```bash
pip install openai
export LLM_PROVIDER=openai
export OPENAI_API_KEY=sk-xxxx
uvicorn app.main:app --reload
```

