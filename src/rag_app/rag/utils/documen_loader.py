from pypdf import PdfReader
from langchain_unstructured import UnstructuredLoader


class DocumentLoader:
    def __init__(self):
        pass

    def load_pdf_document(self, file_path: str) -> list[str]:
        reader = PdfReader(file_path)
        pages_text = (page.extract_text() or "" for page in reader.pages)
        raw_text = "\n\n".join(text for text in pages_text if text.strip())
        return raw_text

    def load_document(file_path: str):
        print("Ingesting")
        loader = UnstructuredLoader(
            file_path=file_path, chunking_strategy="basic", max_characters=100000000
        )
        return loader.load()
