import pytest
import asyncio
from app.orchestrator import Orchestrator

@pytest.mark.asyncio
async def test_orchestrator_mock():
    orch = Orchestrator(provider="mock")
    res = await orch.run("deployment CI/CD")
    assert "query" in res
    assert isinstance(res["hits"], list)
    assert isinstance(res["analyses"], list)
    assert "report" in res
    assert len(res["hits"]) > 0
