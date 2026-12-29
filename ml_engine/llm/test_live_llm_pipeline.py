import json
import sys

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

    assert result["llm_status"]["status"] == "success", (
        "LLM returned fallback: "
        + str(result["llm_status"].get("reason"))
    )

    assert isinstance(result["overall_explanation"], str)
    assert result["overall_explanation"].strip()

    assert isinstance(
        result["skill_gap_analysis"]["llm_explanation"], str
    )

    assert isinstance(
        result["strength_analysis"]["llm_explanation"], str
    )

    recommendations = result["learning_recommendations"]["llm_results"]

    assert isinstance(recommendations, list)
    assert len(recommendations) > 0

    assert "evidence_validation" in result
    assert "recommendation_quality" in result

    print("LLM STATUS:", result["llm_status"]["status"])

    print("\nOVERALL EXPLANATION:")
    print(result["overall_explanation"])

    print("\nSKILL GAP EXPLANATION:")
    print(result["skill_gap_analysis"]["llm_explanation"])

    print("\nSTRENGTH EXPLANATION:")
    print(result["strength_analysis"]["llm_explanation"])

    print("\nLEARNING RECOMMENDATIONS:")
    print(json.dumps(recommendations, indent=4))

    print("\nEVIDENCE VALIDATION:")
    print(json.dumps(result["evidence_validation"], indent=4))

    print("\nRECOMMENDATION QUALITY:")
    print(json.dumps(result["recommendation_quality"], indent=4))

    print("\nRANKING:")
    print(json.dumps(result["ranking"], indent=4))

    print("\nLIVE PIPELINE TEST PASSED")

except Exception as error:
    print("\nLIVE PIPELINE TEST FAILED")
    print(type(error).__name__, ":", error)
    sys.exit(1)
