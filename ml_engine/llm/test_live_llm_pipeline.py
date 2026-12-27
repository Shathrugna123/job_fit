import json

from ml_engine.llm.llm_pipeline import analyze_candidate


resume_data = {
    "skills": ["Python", "Django", "PostgreSQL"],
    "education": [{"degree": "B.Tech Computer Science"}],
    "experience": [],
    "projects": [{"name": "JobFit AI"}],
    "certifications": []
}

jd_data = {
    "job_info": {
        "title": "Python Backend Developer"
    },
    "required_skills": [
        "Python",
        "Django",
        "Docker",
        "PostgreSQL"
    ],
    "preferred_skills": [
        "AWS",
        "Git"
    ]
}

ranking_data = {
    "hybrid_score": 0.85,
    "tfidf_score": 0.80,
    "bm25_score": 0.75,
    "semantic_score": 0.90,
    "transformer_score": 0.85,
    "bert_score": 0.88
}


print("\n========== LIVE JOBFIT AI TEST ==========\n")

try:

    result = analyze_candidate(
        resume_data,
        jd_data,
        ranking_data
    )

    print("OVERALL EXPLANATION:")
    print(result["overall_explanation"])

    print("\nSKILL GAP EXPLANATION:")
    print(result["skill_gap_analysis"]["llm_explanation"])

    print("\nSTRENGTH EXPLANATION:")
    print(result["strength_analysis"]["llm_explanation"])

    print("\nLEARNING RECOMMENDATIONS:")

    for item in result["learning_recommendations"]["llm_results"]:

        print("\nSkill:", item["skill"])
        print("Priority:", item["priority"])
        print("Purpose:", item["purpose"])
        print("Topics:", item["topics_to_learn"])
        print("Exercise:", item["practical_exercise"])
        print("Mini project:", item["mini_project"])

    print("\nRANKING:")
    print(json.dumps(result["ranking"], indent=4))

    print("\nLIVE PIPELINE TEST PASSED")

except Exception as error:

    print("\nLIVE PIPELINE TEST FAILED")
    print(type(error).__name__, ":", error)

