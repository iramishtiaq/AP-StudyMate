from services.document_loader import DocumentLoader
from services.chunker import TextChunker
from services.embeddings import EmbeddingService
from services.vectorstore import VectorStoreService
from services.retriever import RetrieverService

# Load document
text = DocumentLoader.load_document("data/csa.pptx")

# Split into chunks
chunks = TextChunker.split_text(text)

# Create embedding model
embedding_model = EmbeddingService.get_embedding_model()

# Create or load vector database
if VectorStoreService.database_exists():
    print("Loading existing database...")
    vectorstore = VectorStoreService.load_vectorstore(embedding_model)
else:
    print("Creating database...")
    vectorstore = VectorStoreService.create_vectorstore(
        chunks,
        embedding_model
    )

# Create retriever
retriever = RetrieverService.get_retriever(vectorstore)

# Ask a question



docs = retriever.invoke("What is recursion?")

print(f"Retrieved {len(docs)} documents\n")

for i, doc in enumerate(docs, start=1):
    print("=" * 60)
    print(f"Chunk {i}")
    print("=" * 60)
    print(doc.page_content)
    print()
