
def create_matching_output(
    candidate,
    job_title,
    similarity_score,
    skill_results
):

    result = {
        "candidate": candidate,
        "job_title": job_title,
        "tfidf_similarity": similarity_score,
        "matched_skills": skill_results["matched_skills"],
        "missing_skills": skill_results["missing_skills"]
    }

    return result
if __name__ == "__main__":

    skill_results = {
        "matched_skills": ["django", "python", "pytorch"],
        "missing_skills": ["java", "postgresql"]
    }

    result = create_matching_output(
        candidate="Candidate 1",
        job_title="Python Developer",
        similarity_score=0.2337,
        skill_results=skill_results
    )

    import json

    print(json.dumps(result, indent=4))