import os

from pinecone import Pinecone, ServerlessSpec
from langchain_unstructured import UnstructuredLoader

PINECONE_API_KEY = os.getenv("PINECONE_API_KEY")


class PineconeClient:
    def __init__(self):
        pass

    def get_client(self):
        return Pinecone(api_key=PINECONE_API_KEY)

    def create_index(self, name: str):
        client = self.get_client()
        if client.has_index(name):
            print(f"Index '{name}' found, deleting...")
            self.delete_index(name)
        client.create_index(
            name=name,
            vector_type="dense",
            dimension=1536,
            metric="cosine",
            spec=ServerlessSpec(cloud="aws", region="us-east-1"),
        )
        print(f"Index '{name}' created")

    def delete_index(self, name: str):
        client = self.get_client()
        client.delete_index(name)
