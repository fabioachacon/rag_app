
from .pinecone_client import PineconeClient


def create_pinecone_store():
    return PineconeClient()
