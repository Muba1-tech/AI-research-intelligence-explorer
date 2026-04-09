from sentence_transformers import SentenceTransformer
import faiss
import numpy as np

model = SentenceTransformer("all-MiniLM-L6-v2")

class VectorDB:
    def __init__(self):
        self.index = faiss.IndexFlatL2(384)
        self.texts = []

    def add(self, papers):
        """Add papers to the vector database."""
        if not papers:
            return
        embeddings = model.encode([p["summary"] for p in papers])
        # FAISS requires float32 dtype arrays
        self.index.add(np.array(embeddings, dtype=np.float32))
        self.texts.extend(papers)

    def search(self, query, k=5):
        """Search for similar papers."""
        if not self.texts:
            return []
        q_emb = model.encode([query])
        # Ensure k doesn't exceed available results
        k = min(k, len(self.texts))
        D, I = self.index.search(np.array(q_emb, dtype=np.float32), k)
        return [self.texts[i] for i in I[0] if i < len(self.texts)]
