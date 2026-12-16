
from pathlib import Path
from pdf_extractor import extract_pdf
from save_text import save_text

project_root = Path(__file__).resolve().parents[2]

pdf_path = project_root / "dataset" / "resumes" / "sample_resume.pdf"

output_path = project_root / "dataset" / "resumes" / "extracted_resume.txt"

try:
    text = extract_pdf(str(pdf_path))
    save_text(text, str(output_path))

except Exception as e:
    print("Error:", e)

