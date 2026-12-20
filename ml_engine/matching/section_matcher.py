
from ml_engine.matching.transformer_model import (
    generate_transformer_embeddings
)

from sklearn.metrics.pairwise import cosine_similarity


def convert_to_text(data):

    if isinstance(data, list):
        return " ".join(convert_to_text(item) for item in data)

    if isinstance(data, dict):
        return " ".join(
            convert_to_text(value)
            for value in data.values()
        )

    return str(data) if data else ""


def calculate_section_similarity(resume_section, jd_section):

    resume_text = convert_to_text(resume_section)
    jd_text = convert_to_text(jd_section)

    if not resume_text.strip() or not jd_text.strip():
        return 0.0

    embeddings = generate_transformer_embeddings([
        resume_text,
        jd_text
    ])

    score = cosine_similarity(
        embeddings[0:1],
        embeddings[1:2]
    )[0][0]

    return round(float(score), 4)


def match_resume_sections(resume_data, jd_data):

    job_info = jd_data.get("job_info", {})

    # Use JD title, role and skills when responsibilities are absent
    jd_fallback = [
        job_info.get("job_title", ""),
        job_info.get("role", ""),
        *jd_data.get("required_skills", []),
        *jd_data.get("preferred_skills", [])
    ]

    jd_experience_target = (
        jd_data.get("responsibilities") or jd_fallback
    )

    jd_projects_target = (
        jd_data.get("responsibilities") or jd_fallback
    )

    section_scores = {

        "skills_similarity": calculate_section_similarity(
            resume_data.get("skills", []),
            jd_data.get("required_skills", [])
            + jd_data.get("preferred_skills", [])
        ),

        "experience_similarity": calculate_section_similarity(
            resume_data.get("experience", []),
            jd_experience_target
        ),

        "projects_similarity": calculate_section_similarity(
            resume_data.get("projects", []),
            jd_projects_target
        )
    }

    return section_scores


def calculate_weighted_score(section_scores):

    final_score = (
        section_scores["skills_similarity"] * 0.50
        + section_scores["experience_similarity"] * 0.30
        + section_scores["projects_similarity"] * 0.20
    )

    return round(final_score, 4)
