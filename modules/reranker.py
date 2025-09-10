from sentence_transformers import CrossEncoder
from rag_restaurants import config

reranker = CrossEncoder(config.CROSS_ENCODER_MODEL)

def rerank(query, candidates):
    pairs = [(query, doc["text"]) for doc in candidates]
    scores = reranker.predict(pairs)
    ranked = sorted(zip(candidates, scores), key=lambda x: x[1], reverse=True)
    
    return [c for c, s in ranked]
