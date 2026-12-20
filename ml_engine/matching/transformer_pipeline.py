from ml_engine.matching.section_matcher import (
    match_resume_sections,
    calculate_weighted_score
)


def calculate_transformer_match(resume_data, jd_data):

    section_scores = match_resume_sections(
        resume_data,
        jd_data
    )

    final_score = calculate_weighted_score(
        section_scores
    )

    return {
        "section_scores": section_scores,
        "transformer_score": final_score
    }