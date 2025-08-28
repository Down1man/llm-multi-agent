import os
from typing import List
import heapq

class RetrieverAgent:
    def __init__(self, docs_path: str = "data/docs"):
        self.docs_path = docs_path
        self.index = []
        self._build_index()

    def _build_index(self):
        self.index = []
        if not os.path.isdir(self.docs_path):
            return
        for p in os.listdir(self.docs_path):
            fp = os.path.join(self.docs_path, p)
            try:
                with open(fp, "r", encoding="utf-8") as f:
                    content = f.read()
                self.index.append((p, content))
            except Exception:
                continue

    def _score(self, query: str, text: str) -> int:
        # naive scoring: count common words
        qset = set(query.lower().split())
        words = text.lower().split()
        return sum(1 for w in words if w in qset)

    def search(self, query: str, top_k: int = 3) -> List[str]:
        heap = []
        for name, text in self.index:
            score = self._score(query, text)
            heapq.heappush(heap, (-score, name, text))
        results = []
        while heap and len(results) < top_k:
            score, name, text = heapq.heappop(heap)
            results.append(text[:1000])  # return excerpt
        return results
