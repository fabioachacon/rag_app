from .pinecone_client import PineconeClient


class PineconeVectorStore:
    def __init__(self, client: PineconeClient):
        self.client = client

    def create(self, name: str):
        self.client.create_index(name)

    def delete(self, name):
        self.client.delete_index(name)

    def store(self):
        pass
