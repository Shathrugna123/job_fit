
from pathlib import Path

from ml_engine.resume_parser.pdf_extractor import extract_pdf
from ml_engine.resume_extractor.structured_output import create_resume_output

from ml_engine.jd_extractor.jd_text_extractor import extract_jd_text
from ml_engine.jd_extractor.structured_output import create_jd_output

from ml_engine.matching.structured_semantic_matcher import (
    calculate_structured_similarity
)


def rank_jobs(resume_path, jd_folder):

    resume_text = extract_pdf(Path(resume_path))
    resume_data = create_resume_output(resume_text)

    jd_folder = Path(jd_folder)
    jd_files = list(jd_folder.glob("*.pdf"))

    results = []

    for jd_path in jd_files:

        jd_text = extract_jd_text(jd_path)
        jd_data = create_jd_output(jd_text)

        score = calculate_structured_similarity(
            resume_data,
            jd_data
        )

        results.append({
            "job": jd_path.stem,
            "job_title": jd_data["job_info"]["job_title"],
            "semantic_similarity": score
        })

    results.sort(
        key=lambda item: item["semantic_similarity"],
        reverse=True
    )

    return results
