from langchain_chroma import Chroma


class VectorStoreService:

    DB_PATH = "data/chroma_db"
    COLLECTION_NAME = "ap_studymate"

    COLLECTION_METADATA = {
        "hnsw:space": "cosine",
    }

    @classmethod
    def create_vectorstore(cls, chunks, embedding_model):

        vectorstore = Chroma(
            persist_directory=cls.DB_PATH,
            embedding_function=embedding_model,
            collection_name=cls.COLLECTION_NAME,
            collection_metadata=cls.COLLECTION_METADATA,
        )

        try:
            vectorstore.delete_collection()
        except Exception:
            pass

        vectorstore = Chroma.from_documents(
            documents=chunks,
            embedding=embedding_model,
            persist_directory=cls.DB_PATH,
            collection_name=cls.COLLECTION_NAME,
            collection_metadata=cls.COLLECTION_METADATA,
        )

        return vectorstore

    @classmethod
    def load_vectorstore(cls, embedding_model):
        return Chroma(
            persist_directory=cls.DB_PATH,
            embedding_function=embedding_model,
            collection_name=cls.COLLECTION_NAME,
            collection_metadata=cls.COLLECTION_METADATA,
        )