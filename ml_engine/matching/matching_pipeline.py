
import json

from ml_engine.resume_extractor.resume_input import get_resume_path
from ml_engine.resume_extractor.structured_output import create_resume_output
from ml_engine.resume_parser.pdf_extractor import extract_pdf
from ml_engine.resume_parser.docx_extractor import extract_doc

from ml_engine.jd_extractor.jd_input import get_jd_path
from ml_engine.jd_extractor.jd_text_extractor import extract_jd_text
from ml_engine.jd_extractor.structured_output import create_jd_output

from ml_engine.matching.tfidf_matcher import (
    generate_tfidf_vectors,
    calculate_similarity
)

from ml_engine.matching.skill_matcher import compare_skills
from ml_engine.matching.matching_output import create_matching_output


def run_matching():

    # 1. Get resume
    resume_path = get_resume_path()

    if resume_path.suffix.lower() == ".pdf":
        resume_text = extract_pdf(resume_path)

    elif resume_path.suffix.lower() == ".docx":
        resume_text = extract_doc(resume_path)

    else:
        raise ValueError("Only PDF and DOCX resumes are supported.")

    # 2. Get JD
    jd_path = get_jd_path()
    jd_text = extract_jd_text(jd_path)

    # 3. Extract structured information
    resume_data = create_resume_output(resume_text)
    jd_data = create_jd_output(jd_text)

    # 4. Generate TF-IDF vectors
    vectors, vectorizer = generate_tfidf_vectors(
        resume_text,
        jd_text
    )

    # 5. Calculate similarity
    similarity_score = calculate_similarity(vectors)

    # 6. Compare skills
    skill_results = compare_skills(
        resume_data["skills"],
        jd_data["required_skills"]
    )

    # 7. Generate matching report
    result = create_matching_output(
        candidate=resume_data["candidate"],
        job_title=jd_data["job_info"]["job_title"],
        similarity_score=similarity_score,
        skill_results=skill_results
    )

    return result


if __name__ == "__main__":

    result = run_matching()

    print("\n========== JOBFIT AI MATCHING REPORT ==========\n")
    print(json.dumps(result, indent=4, ensure_ascii=False))
