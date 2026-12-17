
import json

from ml_engine.resume_extractor.resume_input import get_resume_path

from ml_engine.resume_parser.pdf_extractor import extract_pdf
from ml_engine.resume_parser.docx_extractor import extract_doc

from ml_engine.preprocessing.preprocess import preprocess_resume

from ml_engine.resume_extractor.Candidate import extract_candidate_info
from ml_engine.resume_extractor.skill import extract_skills
from ml_engine.resume_extractor.education import extract_education
from ml_engine.resume_extractor.experience import extract_experience
from ml_engine.resume_extractor.project import extract_projects
from ml_engine.resume_extractor.certification import extract_certifications
from ml_engine.resume_extractor.publication import extract_publications
from ml_engine.resume_extractor.achievement import extract_achievements
from ml_engine.resume_extractor.internship import extract_internships


def create_resume_output(text):

    resume_data = {
        "candidate": extract_candidate_info(text),

        "skills": extract_skills(text),

        "education": extract_education(text),

        "experience": extract_experience(text),

        "projects": extract_projects(text),

        "certifications": extract_certifications(text),

        "publications": extract_publications(text),

        "achievements": extract_achievements(text),

        "internships": extract_internships(text)
    }

    return resume_data


if __name__ == "__main__":

    # Step 1: Get resume file path
    file_path = get_resume_path()

    # Step 2: Extract text from PDF or DOCX
    if file_path.suffix.lower() == ".pdf":
        raw_text = extract_pdf(file_path)

    elif file_path.suffix.lower() == ".docx":
        raw_text = extract_doc(file_path)

    else:
        raise ValueError("Only PDF and DOCX files are supported.")

    # Step 3: Preprocess resume text
    preprocessing_result = preprocess_resume(raw_text)

    clean_text = preprocessing_result["clean_text"]

    # Step 4: Extract structured information
    # Use original text to preserve names, capitalization and section headings.
    result = create_resume_output(raw_text)

    # Step 5: Display JSON output
    print("\n========== RESUME ANALYSIS ==========\n")

    print(json.dumps(result, indent=4, ensure_ascii=False))
