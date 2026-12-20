
from pathlib import Path

from ml_engine.resume_parser.pdf_extractor import extract_pdf
from ml_engine.resume_extractor.structured_output import create_resume_output

from ml_engine.jd_extractor.jd_text_extractor import extract_jd_text
from ml_engine.jd_extractor.structured_output import create_jd_output

from ml_engine.matching.transformer_pipeline import (
    calculate_transformer_match
)


def rank_jobs(resume_path, jd_folder):

    resume_path = Path(resume_path)
    jd_folder = Path(jd_folder)

    # Extract resume once
    resume_text = extract_pdf(resume_path)
    resume_data = create_resume_output(resume_text)

    results = []

    # Process every job description
    for jd_path in jd_folder.glob("*.pdf"):

        jd_text = extract_jd_text(jd_path)
        jd_data = create_jd_output(jd_text)

        match_results = calculate_transformer_match(
            resume_data,
            jd_data
        )

        job_info = jd_data.get("job_info", {})

        results.append({
            "job_title": job_info.get("job_title"),
            "company": job_info.get("company"),
            "jd_file": jd_path.name,
            "section_scores": match_results["section_scores"],
            "transformer_score": match_results["transformer_score"]
        })

    results.sort(
        key=lambda item: item["transformer_score"],
        reverse=True
    )

    return results
