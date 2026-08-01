from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter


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
                # Keep the whole slide together
                content = document.page_content.strip()

                if content:
                    final_chunks.append(
                        Document(
                            page_content=content,
                            metadata=document.metadata.copy()
                        )
                    )

            elif source.endswith(".pdf"):
                pdf_chunks = pdf_splitter.split_documents([document])

                for index, chunk in enumerate(pdf_chunks):
                    chunk.metadata["chunk_index"] = index
                    final_chunks.append(chunk)

            else:
                generic_chunks = pdf_splitter.split_documents([document])
                final_chunks.extend(generic_chunks)

        return final_chunks