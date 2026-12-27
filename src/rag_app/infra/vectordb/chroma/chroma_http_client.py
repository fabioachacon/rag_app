import os
import chromadb
from chromadb import Collection
from chromadb.api.types import EmbeddingFunction

CHROMADB_HOST = os.getenv("CHROMADB_HOST")
CHROMADB_PORT = os.getenv("CHROMADB_PORT")


class ChromaHttpClient:
    def __init__(self, embedding_function: EmbeddingFunction):
        self.embedding_function = embedding_function

    def get_client(self):
        return chromadb.HttpClient(host=CHROMADB_HOST, port=CHROMADB_PORT)

    def create_collection(self, name=""):
        client = self.get_client()
        return client.create_collection(
            name=name, embedding_function=self.embedding_function
        )

    def get_collection(self, name: str):
        client = self.get_client()
        return client.get_collection(name, embedding_function=self.embedding_function)

    def get_or_create_collection(self, collection_name: str) -> Collection:
        if collection_name == "" or collection_name == None:
            raise ValueError("Paramater collection_name is required")
        client = self.get_client()
        return client.get_or_create_collection(
            name=collection_name, embedding_function=self.embedding_function
        )
