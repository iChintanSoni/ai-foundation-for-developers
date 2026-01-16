from langchain_core.vectorstores import VectorStore

async def hybrid_search(
    vector_store: VectorStore,
    query: str,
    k: int = 3,
    metadata_filter: dict | None = None,
):
    return await vector_store.asimilarity_search_with_score(
        query=query,
        k=k,
        filter=metadata_filter,
        ranker_type="weighted",
        ranker_params={"weights": [0.6, 0.4]}
    )
