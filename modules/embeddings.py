from sentence_transformers import SentenceTransformer
from rag_restaurants import config

embedder = SentenceTransformer(config.EMBEDDING_MODEL)

def embed_texts(texts):
    return embedder.encode(texts, convert_to_numpy=True)