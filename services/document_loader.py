from pathlib import Path
import fitz  # PyMuPDF
from pptx import Presentation


class DocumentLoader:

    @staticmethod
    def load_pdf(file_path):
        """Extract text from a PDF file."""

        text = ""

        pdf = fitz.open(file_path)

        for page in pdf:
            text += page.get_text()

        pdf.close()

        return text

    @staticmethod
    def load_pptx(file_path):
        """Extract text from a PowerPoint file."""

        text = ""

        presentation = Presentation(file_path)

        for slide in presentation.slides:

            for shape in slide.shapes:

                if hasattr(shape, "text"):
                    text += shape.text + "\n"

        return text

    @staticmethod
    def load_document(file_path):
        """Automatically detect file type."""

        extension = Path(file_path).suffix.lower()

        if extension == ".pdf":
            return DocumentLoader.load_pdf(file_path)

        elif extension == ".pptx":
            return DocumentLoader.load_pptx(file_path)

        else:
            raise ValueError(f"Unsupported file type: {extension}")