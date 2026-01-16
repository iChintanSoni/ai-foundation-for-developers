from langchain_ollama import OllamaEmbeddings

def get_embeddings():
    return OllamaEmbeddings(
        model="nomic-embed-text-v2-moe",
        base_url="http://localhost:11434"
    )