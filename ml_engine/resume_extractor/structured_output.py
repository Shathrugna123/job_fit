
import json
from ml_engine.resume_extractor.resume_input import get_resume_path
from ml_engine.resume_parser.pdf_extractor import extract_text_from_pdf
from ml_engine.resume_parser.docx_extractor import extract_text_from_docx

from ml_engine.preprocessing.preprocess import preprocess_resume

from ml_engine.resume_extractor.Candidate import extract_candidate_info
from ml_engine.resume_extractor.skill import extract_skills
from ml_engine.resume_extractor.education import extract_education
from ml_engine.resume_extractor.experience import extract_experience
from ml_engine.resume_extractor.project import extract_projects

def create_resume_output(text):

    resume_data = {
        "candidate": extract_candidate_info(text),
        "skills": extract_skills(text),
        "education": extract_education(text),
        "experience": extract_experience(text),
        "projects": extract_projects(text)
    }

    return resume_data


if __name__ == "__main__":

    file_path = get_resume_path()

    if file_path.suffix.lower() == ".pdf":
        raw_text = extract_text_from_pdf(file_path)

    elif file_path.suffix.lower() == ".docx":
        raw_text = extract_text_from_docx(file_path)

    else:
        raise ValueError("TXT extraction is not implemented yet.")

    clean_text = preprocess_resume(raw_text)

    result = create_resume_output(clean_text)

    print("\n========== RESUME ANALYSIS ==========\n")

    print(json.dumps(result, indent=4))
