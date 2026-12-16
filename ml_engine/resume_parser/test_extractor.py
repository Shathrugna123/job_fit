
from pathlib import Path
from pdf_extractor import extract_pdf
from docx_extractor import extract_doc

project_root = Path(__file__).resolve().parents[2]
resume_folder = project_root / "dataset" / "resumes"

# PDF TEST
pdf_path = resume_folder / "sample_resume.pdf"

print("\n========== PDF TEST ==========")

try:
    pdf_text = extract_pdf(str(pdf_path))
    print(pdf_text)
    print("\nPDF extraction successful!")

except Exception as e:
    print("PDF Error:", e)


# DOCX TEST
docx_path = resume_folder / "sample_resume.docx"

print("\n========== DOCX TEST ==========")

try:
    docx_text = extract_doc(str(docx_path))
    print(docx_text)
    print("\nDOCX extraction successful!")

except Exception as e:
    print("DOCX Error:", e)
