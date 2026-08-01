from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter
from services.content_router import detect_content_type

class TextChunker:

    @staticmethod
    def split_documents(documents):
        """
        Split documents based on file type while preserving metadata.

        PPTX:
        - Keep each slide as one chunk.
        - Preserves worked examples, code, and slide structure.

        PDF:
        - Split using paragraph boundaries first.
        - Use smaller overlap to reduce duplicated vocabulary entries.
        """

        final_chunks = []

        pdf_splitter = RecursiveCharacterTextSplitter(
            chunk_size=700,
            chunk_overlap=80,
            separators=["\n\n", "\n", ". ", " ", ""]
        )

        for document in documents:
            source = document.metadata.get("source", "").lower()

            if source.endswith(".pptx"):
                content = document.page_content.strip()

                if content:
                    content_type = detect_content_type(content)

                    metadata = document.metadata.copy()
                    metadata["content_type"] = content_type.value
                    metadata["chunk_index"] = 0

                    final_chunks.append(
                        Document(
                            page_content=content,
                            metadata=metadata,
                        )
                    )

            elif source.endswith(".pdf"):
                pdf_chunks = pdf_splitter.split_documents([document])

                for index, chunk in enumerate(pdf_chunks):
                    content_type = detect_content_type(
                        chunk.page_content
                    )

                    chunk.metadata["chunk_index"] = index
                    chunk.metadata["content_type"] = (
                        content_type.value
                    )

                    final_chunks.append(chunk)

            else:
                generic_chunks = pdf_splitter.split_documents(
                    [document]
                )

                for index, chunk in enumerate(generic_chunks):
                    content_type = detect_content_type(
                        chunk.page_content
                    )

                    chunk.metadata["chunk_index"] = index
                    chunk.metadata["content_type"] = (
                        content_type.value
                    )

                    final_chunks.append(chunk)

        return final_chunks