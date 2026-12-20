
from pathlib import Path

from ml_engine.resume_parser.pdf_extractor import extract_pdf
from ml_engine.resume_extractor.structured_output import create_resume_output

from ml_engine.jd_extractor.jd_text_extractor import extract_jd_text
from ml_engine.jd_extractor.structured_output import create_jd_output

from ml_engine.matching.structured_semantic_matcher import (
    calculate_structured_similarity
)


def rank_candidates(resume_folder, jd_path):

    resume_folder = Path(resume_folder)

    resume_files = list(resume_folder.glob("*.pdf"))

    # Extract JD information once
    jd_text = extract_jd_text(Path(jd_path))
    jd_data = create_jd_output(jd_text)

    results = []

    # Process each candidate
    for resume_path in resume_files:

        resume_text = extract_pdf(resume_path)
        resume_data = create_resume_output(resume_text)

        score = calculate_structured_similarity(
            resume_data,
            jd_data
        )

        results.append({
            "candidate": resume_path.stem,
            "semantic_similarity": score
        })

    # Rank candidates
    results.sort(
        key=lambda item: item["semantic_similarity"],
        reverse=True
    )

    return results
