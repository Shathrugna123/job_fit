
from ml_engine.matching.embedding_matcher import generate_embeddings
from sklearn.metrics.pairwise import cosine_similarity


def calculate_structured_similarity(resume_data, jd_data):

    # Extract resume information
    resume_skills = resume_data.get("skills", [])
    resume_experience = resume_data.get("experience", [])
    resume_projects = resume_data.get("projects", [])

    # Extract JD information
    jd_required_skills = jd_data.get("required_skills", [])
    jd_responsibilities = jd_data.get("responsibilities", [])

    # Convert structured information into text
    resume_text = " ".join(
        resume_skills +
        [str(item) for item in resume_experience] +
        [str(item) for item in resume_projects]
    )

    jd_text = " ".join(
        jd_required_skills +
        [str(item) for item in jd_responsibilities]
    )

    # Generate embeddings
    embeddings = generate_embeddings([
        resume_text,
        jd_text
    ])

    # Calculate similarity
    score = cosine_similarity(
        embeddings[0:1],
        embeddings[1:2]
    )[0][0]

    return round(float(score), 4)
