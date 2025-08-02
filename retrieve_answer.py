from sentence_transformers import SentenceTransformer
import numpy as np
import faiss

def retrieve_chunks(question, chunks, index, k=5):
    embedder = SentenceTransformer('all-MiniLM-L6-v2')
    q_emb = embedder.encode([question])
    D, I = index.search(np.array(q_emb), k)
    return [chunks[i] for i in I[0]]
