import asyncio
from common.embeddings import get_embeddings
from common.search import hybrid_search
from common.vector_store import create_vector_store
from documents import load_documents

def trim(text, length=90):
    return text[:length] + "..." if len(text) > length else text

def print_results(results):
    for doc, score in results:
        print(f"Score: {score:.4f}")
        print(f"Text : {trim(doc.page_content)}")
        print(f"Meta : {doc.metadata}\n")

async def main():
    embeddings = get_embeddings()
    documents = load_documents()

    vector_store = create_vector_store(embeddings, documents)
    query = "Why is hybrid search better than keyword search?"
    print("\n=== Hybrid Search (No Filter) ===\n")
    results = await hybrid_search(vector_store, query)
    print_results(results)

    print("\n=== Hybrid Search (Filter: category=search) ===\n")
    results = await hybrid_search(
        vector_store,
        query,
        metadata_filter={"category": "search"}
    )
    print_results(results)

    print("\n=== Hybrid Search (Filter: category=search, level=beginner) ===\n")
    results = await hybrid_search(
        vector_store,
        query,
        metadata_filter={
            "category": "search",
            "level": "beginner"
        }
    )
    print_results(results)


if __name__ == "__main__":
    asyncio.run(main())
