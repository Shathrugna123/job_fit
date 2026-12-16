
import pymupdf

def extract_pdf(pdf_path):

    try:
        doc = pymupdf.open(pdf_path)

        text = ""

        for page in doc:
            text += page.get_text() + "\n"

        doc.close()

        if not text.strip():
            raise ValueError("No readable text found in PDF")

        return text

    except FileNotFoundError:
        raise FileNotFoundError("PDF file not found")

    except Exception as e:
        raise ValueError(f"PDF extraction failed: {e}")
