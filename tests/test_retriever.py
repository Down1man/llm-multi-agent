from app.agents.retriever import RetrieverAgent

def test_retriever(tmp_path):
    d = tmp_path/"docs"
    d.mkdir()
    f = d/"a.txt"
    f.write_text("hello world. this is about deployment and docker.")
    r = RetrieverAgent(docs_path=str(d))
    hits = r.search("deployment docker", top_k=1)
    assert len(hits)==1
    assert "docker" in hits[0].lower()
