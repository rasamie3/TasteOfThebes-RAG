def semantic_search(store, query_embedding, top_k=5, filter_fn=None):
    return store.query(query_embedding, 
                       top_k=top_k,
                       filter_fn=filter_fn)