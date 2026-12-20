
from pathlib import Path

from ml_engine.resume_parser.pdf_extractor import extract_pdf
from ml_engine.resume_extractor.structured_output import create_resume_output

from ml_engine.jd_extractor.jd_text_extractor import extract_jd_text
from ml_engine.jd_extractor.structured_output import create_jd_output

from ml_engine.matching.structured_semantic_matcher import (
    calculate_structured_similarity
)


def run_structured_matching(resume_path, jd_path):

    # Extract resume text
    resume_text = extract_pdf(Path(resume_path))

    # Extract JD text
    jd_text = extract_jd_text(Path(jd_path))

    # Extract structured information
    resume_data = create_resume_output(resume_text)
    jd_data = create_jd_output(jd_text)

    # Calculate structured semantic similarity
    score = calculate_structured_similarity(
        resume_data,
        jd_data
    )

    return {
        "candidate": resume_data["candidate"],
        "job_title": jd_data["job_info"]["job_title"],
        "semantic_similarity": score
    }
