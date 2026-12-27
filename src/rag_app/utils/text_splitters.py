from langchain_text_splitters import (
    RecursiveCharacterTextSplitter,
    CharacterTextSplitter,
)

from langchain_text_splitters.base import TextSplitter


class TextSplitters:
    def __init__(self, splitter: str):
        self.__splitter = splitter

    def get_splitter(self, chunk_size=1000, chunk_overlap=200, add_start_index=False) -> TextSplitter:
        if self.__splitter == "charachter":
            return self.__charachter(chunk_size, chunk_overlap, add_start_index)
        if self.__splitter == "recursive":
            return self.__recursive(chunk_size, chunk_overlap, add_start_index)

    def __charachter(
        self, chunk_size=1000, chunk_overlap=200, add_start_index=False
    ):
        return CharacterTextSplitter(
            chunk_size=chunk_size,
            chunk_overlap=chunk_overlap,
            add_start_index=add_start_index,
        )

    def __recursive(
        self, chunk_size=1000, chunk_overlap=200, add_start_index=False
    ):
        return RecursiveCharacterTextSplitter(
            chunk_size=chunk_size,
            chunk_overlap=chunk_overlap,
            add_start_index=add_start_index,
        )
