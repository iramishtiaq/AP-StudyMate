from langchain_chroma import Chroma
from pathlib import Path


class VectorStoreService:

    DB_PATH = "data/chroma_db"
    COLLECTION_NAME = "ap_studymate"

    @classmethod
    def create_vectorstore(cls, chunks, embedding_model):

        vectorstore = Chroma(
            persist_directory=cls.DB_PATH,
            embedding_function=embedding_model,
            collection_name=cls.COLLECTION_NAME,
        )

        # Remove existing documents
        try:
            vectorstore.delete_collection()
        except Exception:
            pass

        # Recreate the collection
        vectorstore = Chroma.from_documents(
            documents=chunks,
            embedding=embedding_model,
            persist_directory=cls.DB_PATH,
            collection_name=cls.COLLECTION_NAME,
        )

        return vectorstore

    @classmethod
    def load_vectorstore(cls, embedding_model):
        return Chroma(
            persist_directory=cls.DB_PATH,
            embedding_function=embedding_model,
            collection_name=cls.COLLECTION_NAME,
        )