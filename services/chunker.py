from langchain_text_splitters import RecursiveCharacterTextSplitter
class TextChunker:

    @staticmethod
    def split_text(text):

        splitter = RecursiveCharacterTextSplitter(
            chunk_size=1000,
            chunk_overlap=200,
            separators=["\n\n", "\n", " ", ""]
        )

        chunks = splitter.create_documents([text])

        return chunks