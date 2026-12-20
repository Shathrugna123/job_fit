
from pathlib import Path

from ml_engine.resume_parser.pdf_extractor import extract_pdf
from ml_engine.resume_extractor.structured_output import create_resume_output

from ml_engine.jd_extractor.jd_text_extractor import extract_jd_text
from ml_engine.jd_extractor.structured_output import create_jd_output

from ml_engine.matching.transformer_pipeline import (
    calculate_transformer_match
)


def rank_candidates(resume_folder, jd_path):

    resume_folder = Path(resume_folder)
    jd_path = Path(jd_path)

    # Extract job description
    jd_text = extract_jd_text(jd_path)

    print("\n========== RAW JD TEXT ==========")
    print(jd_text)

    jd_data = create_jd_output(jd_text)

    print("\n========== EXTRACTED RESPONSIBILITIES ==========")
    print(jd_data.get("responsibilities"))
    print("\n========== STRUCTURED JD DATA ==========")
    print(jd_data)
    results = []

    # Process all resume PDFs
    for resume_path in resume_folder.glob("*.pdf"):

        print("\n" + "=" * 50)
        print("Processing:", resume_path.name)

        resume_text = extract_pdf(resume_path)
        resume_data = create_resume_output(resume_text)

        # Debug extracted resume sections
        print("\nRESUME EXPERIENCE:")
        print(resume_data.get("experience"))

        print("\nRESUME PROJECTS:")
        print(resume_data.get("projects"))

        # Calculate transformer matching scores
        match_results = calculate_transformer_match(
            resume_data,
            jd_data
        )

        results.append({
            "candidate": resume_data.get("candidate"),
            "resume_file": resume_path.name,
            "section_scores": match_results["section_scores"],
            "transformer_score": match_results["transformer_score"]
        })

    # Rank candidates by score
    results.sort(
        key=lambda item: item["transformer_score"],
        reverse=True
    )

    return results
