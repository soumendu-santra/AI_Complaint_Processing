# src/components/document_loader.py

from pathlib import Path
from PyPDF2 import PdfReader
from docx import Document


class DocumentLoader:

    @staticmethod
    def load(file_path):

        extension = Path(file_path).suffix.lower()

        if extension == ".txt":

            with open(
                file_path,
                "r",
                encoding="utf-8"
            ) as file:

                return file.read()

        elif extension == ".pdf":

            pdf = PdfReader(file_path)

            text = ""

            for page in pdf.pages:

                extracted = page.extract_text()

                if extracted:
                    text += extracted + "\n"

            return text

        elif extension == ".docx":

            doc = Document(file_path)

            return "\n".join(
                para.text
                for para in doc.paragraphs
            )

        raise ValueError(
            f"Unsupported file type: {extension}"
        )