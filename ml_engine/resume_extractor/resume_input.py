
from pathlib import Path


def get_resume_path():

    file_path = input("Enter resume file path: ").strip()

    path = Path(file_path)

    if not path.exists():
        raise FileNotFoundError("Resume file not found.")

    if path.suffix.lower() not in [".pdf", ".docx"]:
        raise ValueError("Only PDF and DOCX files are supported.")

    return path
