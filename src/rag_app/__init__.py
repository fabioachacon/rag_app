from dotenv import load_dotenv

from .rag.infra.vectordb.chroma.factory import create_chroma_store
from .rag.utils.text_splitters import TextSplitters
from .rag.utils.documen_loader import DocumentLoader

load_dotenv()

FILE_PATH = "../../articles/papers/darwin_godel_machine_open_ended_evolution_of_self_improving_agents.pdf"
COLLECTION_NAME = "test_collection_2"


def main() -> None:
    loaded_documents = DocumentLoader().load_pdf_document(FILE_PATH)
    text_splitter = TextSplitters("recursive").get_splitter()
    document_chunks = text_splitter.split_text(loaded_documents)
   
    vector_store = create_chroma_store(COLLECTION_NAME)
    vector_store.add_chunks(document_chunks)
    results = vector_store.query("What is a Darwin Gödel Machine?", n_results=1)
    print(results)


if __name__ == "__main__":
    main()
