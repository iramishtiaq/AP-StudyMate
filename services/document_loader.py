from pathlib import Path

from langchain_community.document_loaders import PyMuPDFLoader
from langchain_core.documents import Document
from pptx import Presentation


class DocumentLoader:

    @staticmethod
    @staticmethod
    def load_pdf(file_path, original_filename=None):
        """
        Load a PDF as LangChain Document objects.
        Metadata (page number, source file) is preserved.
        """

        loader = PyMuPDFLoader(file_path)
        documents = loader.load()

        # Replace the temporary filename with the original uploaded filename
        if original_filename:
            for doc in documents:
                doc.metadata["source"] = original_filename

        return documents

    @staticmethod
    @staticmethod
    def load_pptx(file_path, original_filename=None):
        """
        Load a PowerPoint file as one Document per slide.
        """

        presentation = Presentation(file_path)
        documents = []

        for slide_number, slide in enumerate(presentation.slides, start=1):

            text = ""

            for shape in slide.shapes:
                if hasattr(shape, "text"):
                    text += shape.text + "\n"

            if text.strip():
                documents.append(
                    Document(
                        page_content=text,
                        metadata={
                            "source": original_filename or Path(file_path).name,
                            "page": slide_number
                        }
                    )
                )

        return documents
    @staticmethod
    def load_document(file_path, original_filename=None):
        """
        Automatically detect file type.
        """

        extension = Path(file_path).suffix.lower()

        if extension == ".pdf":
            return DocumentLoader.load_pdf(
                file_path,
                original_filename
            )

        elif extension == ".pptx":
            return DocumentLoader.load_pptx(
                file_path,
                original_filename
            )
        else:
            raise ValueError(f"Unsupported file type: {extension}")