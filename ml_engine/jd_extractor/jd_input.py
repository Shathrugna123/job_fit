
from pathlib import Path


def get_jd_path():

    file_path = input("Enter job description file path: ").strip()

    path = Path(file_path)

    if not path.exists():
        raise FileNotFoundError("Job description file not found.")

    if path.suffix.lower() not in [".pdf", ".docx", ".txt"]:
        raise ValueError("Only PDF, DOCX and TXT files are supported.")

    return path


if __name__ == "__main__":

    jd_path = get_jd_path()

    print("File selected:", jd_path.name)
    print("File format:", jd_path.suffix.lower())
