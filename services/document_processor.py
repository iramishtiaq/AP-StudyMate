from services.document_loader import DocumentLoader
from services.chunker import TextChunker
from services.embeddings import EmbeddingService
from services.vectorstore import VectorStoreService
class DocumentProcessor:

    @staticmethod
    def process_document(file_path):
        """
        Process a single document and return its chunks.
        """

        text = DocumentLoader.load_document(file_path)

        chunks = TextChunker.split_text(text)

        return chunks

    @staticmethod
    def build_knowledge_base(chunks):
        """
        Create the Chroma vector database.
        """

        embedding_model = EmbeddingService.get_embedding_model()

        VectorStoreService.create_vectorstore(
            chunks,
            embedding_model
        )