from unittest.mock import patch

from ml_engine.full_pipeline import run_jobfit_pipeline


def fake_analysis(resume_data, jd_data, ranking_data):

    assert isinstance(resume_data, dict)
    assert isinstance(jd_data, dict)
    assert isinstance(ranking_data, dict)

    assert "skills" in resume_data
    assert "required_skills" in jd_data
    assert "hybrid_score" in ranking_data

    return {
        "llm_status": {
            "status": "mocked",
            "reason": None
        },
        "skill_gap_analysis": {},
        "strength_analysis": {},
        "learning_recommendations": {},
        "overall_explanation": "Mock analysis for integration testing."
    }


print("\n========== FULL PIPELINE INTEGRATION TEST ==========")

with patch(
    "ml_engine.full_pipeline.analyze_candidate",
    side_effect=fake_analysis
) as mock_analysis:

    result = run_jobfit_pipeline(
        resume_folder="dataset/resumes",
        jd_path="dataset/job_descriptions/jd1.pdf"
    )

assert result["status"] == "completed"
assert result["total_candidates"] > 0
assert len(result["results"]) == result["total_candidates"]

assert mock_analysis.call_count == result["total_candidates"]

for index, candidate in enumerate(result["results"], start=1):

    assert candidate["rank"] == index
    assert candidate["candidate"] is not None
    assert candidate["resume_file"]
    assert isinstance(candidate["hybrid_score"], (int, float))
    assert candidate["analysis"]["llm_status"]["status"] == "mocked"

print("Candidates ranked:", result["total_candidates"])
print("LLM analysis calls:", mock_analysis.call_count)
print("Ranking and analysis integration: PASSED")
print("\nALL FULL PIPELINE INTEGRATION TESTS PASSED")
