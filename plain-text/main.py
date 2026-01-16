import asyncio
from common.embeddings import get_embeddings
from common.search import hybrid_search
from common.vector_store import create_vector_store
from documents import load_documents

def trim(text, length=90):
    return text[:length] + "..." if len(text) > length else text

def print_results(results, title):
    print(f"\n{'-'*20} {title} {'-'*20}")
    if not results:
        print("No results found.")
        return
    for i, (doc, score) in enumerate(results, 1):
        print(f"{i}. Score: {score:.4f}")
        print(f"   Text: {trim(doc.page_content)}")
        print(f"   Meta: {doc.metadata}")

async def main():
    print("Initializing demo...")
    embeddings = get_embeddings()
    documents = load_documents()

    print(f"Indexing {len(documents)} documents...")
    vector_store = create_vector_store(embeddings, documents)
    
    # --- SCENARIO 1: Keyword Search (Simulated) ---
    # Sparse weight 1.0, Dense weight 0.0
    query_kw = "framework"
    print(f"\n\n{'='*50}\nSCENARIO 1: Keyword Search (Simulated)\nQuery: '{query_kw}' (looking for specific tech)\n{'='*50}")
    
    results_kw = await hybrid_search(
        vector_store, 
        query_kw, 
        k=3,
        ranker_type="weighted", 
        ranker_params={"weights": [0.0, 1.0]}
    )
    print_results(results_kw, "Keyword Search Results")
    
    # --- SCENARIO 2: Semantic Search (Simulated) ---
    # Dense weight 1.0, Sparse weight 0.0
    query_sem = "Tasty italian dish with dough"
    print(f"\n\n{'='*50}\nSCENARIO 2: Semantic Search (Simulated)\nQuery: '{query_sem}' (Abstract description)\n{'='*50}")
    
    results_sem = await hybrid_search(
        vector_store, 
        query_sem, 
        k=3,
        ranker_type="weighted",
        ranker_params={"weights": [1.0, 0.0]}
    )
    print_results(results_sem, "Semantic Search Results")

    # --- SCENARIO 3: Hybrid Search (Weighted Ranker) ---
    # Balanced 0.5/0.5
    # Query: "Java travel" -> "Java" (Island vs Language) + "travel" (Context)
    query_hybrid = "Java travel"
    print(f"\n\n{'='*50}\nSCENARIO 3: Hybrid Search (Weighted Ranker)\nQuery: '{query_hybrid}' (Ambiguous term + context)\n{'='*50}")

    results_hybrid = await hybrid_search(
        vector_store, 
        query_hybrid, 
        k=3,
        ranker_type="weighted",
        ranker_params={"weights": [0.5, 0.5]}
    )
    print_results(results_hybrid, "Hybrid Search (Weighted 0.5/0.5)")

    # --- SCENARIO 4: Filtered Search ---
    query_filter = "Deep Learning"
    print(f"\n\n{'='*50}\nSCENARIO 4: Filtered Search\nQuery: '{query_filter}'\n{'='*50}")

    # 4.1 Filter: level='basic' (Should exclude advanced papers)
    results_basic = await hybrid_search(
        vector_store, 
        query_filter, 
        k=3, 
        metadata_filter={"level": "basic"},
        ranker_type="weighted",
        ranker_params={"weights": [0.5, 0.5]}
    )
    print_results(results_basic, "Filter: level='basic'")
    
    # 4.2 Filter: level='advanced'
    results_advanced = await hybrid_search(
        vector_store, 
        query_filter, 
        k=3, 
        metadata_filter={"level": "advanced"},
        ranker_type="weighted",
        ranker_params={"weights": [0.5, 0.5]}
    )
    print_results(results_advanced, "Filter: level='advanced'")

if __name__ == "__main__":
    asyncio.run(main())
