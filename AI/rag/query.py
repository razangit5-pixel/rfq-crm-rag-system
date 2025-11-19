"""
Minimal query script: loads FAISS index and metadata, performs nearest neighbor search with mock embeddings,
returns text and citations.
"""
import os
import json
import sys
import numpy as np
import faiss
from rag.ingest import mock_embed

INDEX_PATH = os.path.join(os.path.dirname(__file__), "rag_index.faiss")
META_PATH = os.path.join(os.path.dirname(__file__), "rag_meta.json")

def query(q: str, k: int = 3):
    if not os.path.exists(INDEX_PATH) or not os.path.exists(META_PATH):
        print("Index or metadata not found. Run rag/ingest.py first.")
        return

    index = faiss.read_index(INDEX_PATH)
    with open(META_PATH, 'r', encoding='utf-8') as f:
        meta = json.load(f)

    vec = mock_embed(q)
    D, I = index.search(np.array([vec]), k)
    results = []
    for dist, idx in zip(D[0], I[0]):
        m = meta[idx]
        results.append({'score': float(dist), 'source': m['source'], 'chunk_id': m['chunk_id'], 'excerpt': m['text_excerpt']})

    answer = """
This is a short answer produced from local documents (mock). See citations below.
"""
    print(answer)
    print("Citations:")
    for i, r in enumerate(results, start=1):
        print(f"[{i}] {r['source']} - chunk {r['chunk_id']} - \"{r['excerpt']}\"")

if __name__ == '__main__':
    if len(sys.argv) < 2:
        print("Usage: python query.py \"your question\"")
    else:
        query(sys.argv[1])
