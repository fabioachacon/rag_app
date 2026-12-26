from pathlib import Path
from langchain_text_splitters import RecursiveCharacterTextSplitter
from pypdf import PdfReader

spliter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)


class TextSplitterUtils:
    def __init__(self):
        pass

    # def split_raw_text_file(self, file_path: str) -> list[str]:
    #     raw_text = Path(file_path).read_text()
    #     splitted_text = self.split_text(text=raw_text)
    #     return splitted_text


    def split_text(
        self, text: str, chunk_size=1000, chunk_overlap=200, add_start_index=False
    ):
        spliter = RecursiveCharacterTextSplitter(
            chunk_size=chunk_size,
            chunk_overlap=chunk_overlap,
            add_start_index=add_start_index,
        )
        return spliter.split_text(text=text)
