
from docx import Document

def extract_doc(doc_path):

    try:
        doc = Document(doc_path)

        text = ""

        for paragraph in doc.paragraphs:
            text += paragraph.text + "\n"

        if not text.strip():
            raise ValueError("No readable text found in DOCX")

        return text

    except FileNotFoundError:
        raise FileNotFoundError("DOCX file not found")

    except Exception as e:
        raise ValueError(f"DOCX extraction failed: {e}")
