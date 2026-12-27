from .chroma_http_client import ChromaHttpClient

BATCH_SIZE = 32


class ChromaVectorStore:
    def __init__(self, client: ChromaHttpClient):
        self.client = client

    def get_collection(self, collection_name: str):
        return self.client.get_collection(collection_name)

    def create_collection(self, collection_name: str):
        self.client.create_collection(collection_name)

    def add_chunks(
        self, collection_name: str, chuncks: list[str], batch_size=BATCH_SIZE
    ):
        collection = self.get_collection(collection_name)
        ids = [f"doc{chunk_idx + 1}" for chunk_idx, chunk in enumerate(chuncks)]
        if batch_size <= 0:
            raise ValueError("batch_size must be greater than zero")
        for start in range(0, len(chuncks), batch_size):
            end = start + batch_size
            collection.add(documents=chuncks[start:end], ids=ids[start:end])

    def query(self, question: str, n_results=3):
        collection = self.get_collection(self.collection_name)
        results = collection.query(query_texts=[question], n_results=n_results)
        return results.get("documents")[0]
