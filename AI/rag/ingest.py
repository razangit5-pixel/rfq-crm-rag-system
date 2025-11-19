"""
Minimal ingest script: reads `rag/docs/*.md`, chunks by characters, creates mock embeddings
and stores vectors + metadata in a local FAISS index file `rag_index.faiss` and `rag_meta.json`.
"""
import os
import json
from glob import glob
import numpy as np
import faiss

DOCS_DIR = os.path.join(os.path.dirname(__file__), "docs")
INDEX_PATH = os.path.join(os.path.dirname(__file__), "rag_index.faiss")
META_PATH = os.path.join(os.path.dirname(__file__), "rag_meta.json")

def mock_embed(text: str, dim: int = 128):
    # deterministic mock embedding: hash characters into vector
    h = sum(ord(c) for c in text) % 10_000
    rng = np.random.RandomState(h)
    return rng.rand(dim).astype('float32')

def chunk_text(text: str, chunk_size: int = 800, overlap: int = 200):
    chunks = []
    start = 0
    while start < len(text):
        end = min(start + chunk_size, len(text))
        chunks.append(text[start:end])
        start = end - overlap
        if start < 0:
            start = 0
    return chunks

def ingest():
    docs = glob(os.path.join(DOCS_DIR, "*.md"))
    vectors = []
    meta = []
    for doc in docs:
        with open(doc, 'r', encoding='utf-8') as f:
            text = f.read()
        chunks = chunk_text(text)
        for i, c in enumerate(chunks):
            vec = mock_embed(c)
            vectors.append(vec)
            meta.append({
                'source': os.path.basename(doc),
                'chunk_id': i,
                'text_excerpt': c[:200]
            })
    if not vectors:
        print("No documents found to ingest.")
        return

    dim = vectors[0].shape[0]
    xb = np.vstack(vectors)
    index = faiss.IndexFlatL2(dim)
    index.add(xb)
    faiss.write_index(index, INDEX_PATH)
    with open(META_PATH, 'w', encoding='utf-8') as f:
        json.dump(meta, f, ensure_ascii=False, indent=2)
    print(f"Ingested {len(vectors)} chunks from {len(docs)} docs.")

if __name__ == '__main__':
    ingest()
