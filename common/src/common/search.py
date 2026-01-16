from langchain_core.vectorstores import VectorStore

def _build_milvus_expression(metadata_filter: dict) -> str:
    expressions = []
    for key, value in metadata_filter.items():
        if isinstance(value, str):
            expressions.append(f"{key} == '{value}'")
        else:
            expressions.append(f"{key} == {value}")
    return " and ".join(expressions)

async def hybrid_search(
    vector_store: VectorStore,
    query: str,
    k: int = 3,
    metadata_filter: dict | None = None,
    ranker_type: str = "weighted",
    ranker_params: dict | None = None,
):
    if ranker_params is None:
        # Default weights for weighted ranker
        ranker_params = {"weights": [0.6, 0.4]}

    expr = _build_milvus_expression(metadata_filter) if metadata_filter else None

    return await vector_store.asimilarity_search_with_score(
        query=query,
        k=k,
        expr=expr,
        ranker_type=ranker_type,
        ranker_params=ranker_params
    )
