from services.rag_pipeline import RAGPipeline

rag = RAGPipeline()

docs = rag.retrieve("What is recursion?")

for doc in docs:
    print(doc.page_content)
    print("-" * 50)