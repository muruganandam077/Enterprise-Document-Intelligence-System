import faiss
from sentence_transformers import SentenceTransformer
import numpy as np
import pickle
import os
from app.core.config import settings

class VectorStore:
    def __init__(self):
        self.model = SentenceTransformer(settings.EMBEDDING_MODEL)
        self.index = None
        self.documents = [] # Metadata store, in production use a real DB
        self._load_index()

    def _load_index(self):
        if os.path.exists(settings.VECTOR_DB_PATH):
            self.index = faiss.read_index(settings.VECTOR_DB_PATH)
            if os.path.exists("documents.pkl"):
                with open("documents.pkl", "rb") as f:
                    self.documents = pickle.load(f)
        else:
            # Dimension for all-MiniLM-L6-v2 is 384
            self.index = faiss.IndexFlatL2(384)

    def add_documents(self, texts: list[str]):
        embeddings = self.model.encode(texts)
        self.index.add(np.array(embeddings).astype("float32"))
        self.documents.extend(texts)
        faiss.write_index(self.index, settings.VECTOR_DB_PATH)
        with open("documents.pkl", "wb") as f:
            pickle.dump(self.documents, f)



    def search(self, query: str, k: int = 3):
        query_vector = self.model.encode([query])
        D, I = self.index.search(np.array(query_vector).astype("float32"), k)
        results = []
        for i, idx in enumerate(I[0]):
            if idx != -1 and idx < len(self.documents):
                results.append({"text": self.documents[idx], "score": float(D[0][i])})
        return results

vector_store = VectorStore()
