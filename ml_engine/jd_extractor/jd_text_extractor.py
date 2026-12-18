
from ml_engine.resume_parser.pdf_extractor import extract_pdf
from ml_engine.resume_parser.docx_extractor import extract_doc


def extract_jd_text(file_path):

    suffix = file_path.suffix.lower()

    if suffix == ".pdf":
        return extract_pdf(file_path)

    elif suffix == ".docx":
        return extract_doc(file_path)

    elif suffix == ".txt":
        with open(file_path, "r", encoding="utf-8") as file:
            return file.read()

    else:
        raise ValueError("Unsupported file format.")


if __name__ == "__main__":

    from ml_engine.jd_extractor.jd_input import get_jd_path

    jd_path = get_jd_path()

    text = extract_jd_text(jd_path)

    print("\n========== JOB DESCRIPTION TEXT ==========\n")
    print(text)
