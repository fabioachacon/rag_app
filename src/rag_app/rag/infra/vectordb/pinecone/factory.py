from .pinecone_vector_store import PineconeVectorStore
from .pinecone_client import PineconeClient


def create_pinecone_store():
    return PineconeVectorStore(PineconeClient())
