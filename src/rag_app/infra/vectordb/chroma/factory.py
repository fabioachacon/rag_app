from .chroma_vector_store import ChromaVectorStore
from .chroma_http_client import ChromaHttpClient
from chromadb.utils.embedding_functions.ollama_embedding_function import (
    OllamaEmbeddingFunction,
)

EMBEDDING_MODEL = "mxbai-embed-large"


def create_chroma_store(collection_name: str):
    embedding_function = OllamaEmbeddingFunction(model_name=EMBEDDING_MODEL)
    chroma_client = ChromaHttpClient(embedding_function)
    return ChromaVectorStore(chroma_client, collection_name)
