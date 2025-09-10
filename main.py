import argparse
import logging

from rag_restaurants.modules.data_loader import fetch_restaurant_data
from rag_restaurants.modules.preprocessing import record_to_text
from rag_restaurants.modules.embeddings import embed_texts
from rag_restaurants.modules.vectorstore import ChromaStore, FaissStore
from rag_restaurants.modules.retriever import semantic_search
from rag_restaurants.modules.reranker import rerank
from rag_restaurants import config

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def get_store(backend):
    if backend == "chroma":
        return ChromaStore()
    elif backend == "faiss":
        return FaissStore()
    else:
        raise ValueError("Unsupported backend")

def main():
    parser = argparse.ArgumentParser(description="Restaurant RAG CLI")
    parser.add_argument("--backend", default=config.VECTOR_BACKEND, help="Vector store backend")
    parser.add_argument("--top_k", type=int, default=config.TOP_K, help="Number of results")
    args = parser.parse_args()

    logger.info("Using backend: %s", args.backend)

    # Load + preprocess
    data = fetch_restaurant_data()
    data = data.get("data", [])
    texts = [record_to_text(r) for r in data]
    embeddings = embed_texts(texts)

    # Index
    store = get_store(args.backend)
    store.add(
        embeddings,
        metadatas=[{"text": t, "rating": r.get("google_rating", 0), "type": r.get("type", "")} for r, t in zip(data, texts)],
        ids=[str(r["_id"]) for r in data]
    )

    # Interactive loop
    while True:
        query = input("\nAsk a question (or 'exit'): ")
        if query.lower() == "exit":
            break

        query_emb = embed_texts([query])[0]
        results = semantic_search(store, query_emb, top_k=args.top_k)
        candidates = results["metadatas"][0]
        reranked = rerank(query, candidates)

        print("\nTop Restaurants:")
        for res in reranked[:5]:
            print("-", res["text"])

if __name__ == "__main__":
    main()