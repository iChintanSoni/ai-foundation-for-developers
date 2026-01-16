from typing import List
from langchain_milvus import Milvus, BM25BuiltInFunction
from langchain_core.embeddings import Embeddings
from langchain_core.documents import Document

_COLLECTION_NAME = "plain_text_hybrid"

def create_vector_store(embeddings: Embeddings, documents: List[Document]):
    return Milvus.from_documents(
        documents=documents,
        embedding=embeddings,
        builtin_function=BM25BuiltInFunction(),
        # `dense` is for Ollama embeddings, `sparse` is the output field of BM25 function
        vector_field=["dense", "sparse"],
        collection_name=_COLLECTION_NAME,
        connection_args={
            "host": "localhost",
            "port": "19530"
        },
        drop_old=True
    )