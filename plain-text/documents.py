from typing import List
from langchain_core.documents import Document

_RAW_DOCUMENTS = [
    {
        "content": "LangChain provides abstractions to build applications using large language models.",
        "source": "langchain_docs",
        "category": "framework",
        "level": "beginner"
    },
    {
        "content": "Milvus is a high-performance vector database designed for scalable similarity search.",
        "source": "milvus_docs",
        "category": "database",
        "level": "beginner"
    },
    {
        "content": "Hybrid search combines dense embeddings with sparse keyword-based retrieval techniques.",
        "source": "ai_blog",
        "category": "search",
        "level": "intermediate"
    },
    {
        "content": "Keyword search excels at exact matches but fails to capture semantic meaning.",
        "source": "search_blog",
        "category": "search",
        "level": "beginner"
    },
    {
        "content": "Dense vector embeddings represent the semantic meaning of text in high-dimensional space.",
        "source": "ml_notes",
        "category": "embeddings",
        "level": "intermediate"
    },
    {
        "content": "Sparse vectors preserve exact tokens such as error codes, IDs, and technical terms.",
        "source": "ml_notes",
        "category": "embeddings",
        "level": "advanced"
    },
    {
        "content": "Ollama allows developers to run embedding and language models locally on their own machines.",
        "source": "ollama_docs",
        "category": "inference",
        "level": "beginner"
    },
    {
        "content": "Retrieval augmented generation systems depend on vector databases for fast context lookup.",
        "source": "rag_paper",
        "category": "rag",
        "level": "advanced"
    },
    {
        "content": "Traditional databases are inefficient for semantic similarity search at scale.",
        "source": "database_blog",
        "category": "database",
        "level": "intermediate"
    },
    {
        "content": "Hybrid retrieval improves accuracy by combining semantic similarity with keyword constraints.",
        "source": "ai_blog",
        "category": "search",
        "level": "advanced"
    }
]

def load_documents() -> List[Document]:
    return [
        Document(
            page_content=item["content"],
            metadata={
                "source": item["source"],
                "category": item["category"],
                "level": item["level"],
            }
        )
        for item in _RAW_DOCUMENTS
    ]