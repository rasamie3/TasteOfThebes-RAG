import chromadb
import faiss
import numpy as np
import logging

logger = logging.getLogger(__name__)

class BaseVectorStore:
    def add(self, embeddings, metadatas, ids): ...
    def query(self, query_embedding, top_k, filter_fn=None): ...

class ChromaStore(BaseVectorStore):
    def __init__(self):
        self.client = chromadb.Client()
        self.collection = self.client.create_collection("restaurants")

    def add(self, embeddings, metadatas, ids):
        # Ensure embeddings are a list of lists (not ndarray)
        if isinstance(embeddings, np.ndarray):
            embeddings = embeddings.tolist()

        self.collection.add(
            embeddings=embeddings,
            metadatas=metadatas,
            ids=ids
        )
        logger.info("Added %d docs to Chroma", len(ids))

    def query(self, query_embedding, top_k=2, filter_fn=None):
        # Convert to list of floats
        if isinstance(query_embedding, np.ndarray):
            query_embedding = query_embedding.tolist()

        results = self.collection.query(
            query_embeddings=[query_embedding],  # [[float, float, ...]]
            n_results=top_k,
            where=filter_fn # or {}
        )
        return results


class FaissStore(BaseVectorStore):
    def __init__(self):
        self.index = None
        self.metadata = []

    def add(self, embeddings, metadatas, ids):
        # Always float32 for FAISS
        embeddings = np.array(embeddings, dtype="float32")
        if self.index is None:
            dim = embeddings.shape[1]
            self.index = faiss.IndexFlatL2(dim)
        self.index.add(embeddings)
        self.metadata.extend(metadatas)
        logger.info("Added %d docs to FAISS", len(ids))

    def query(self, query_embedding, top_k=5, filter_fn=None):
        # Ensure query is float32 and 2D
        query_embedding = np.array(query_embedding, dtype="float32").reshape(1, -1)
        distances, indices = self.index.search(query_embedding, top_k)
        results = [self.metadata[i] for i in indices[0]]
        return {"metadatas": [results]}
