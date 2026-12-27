from ml_engine.matching.hybrid_candidate_ranking import (
    rank_candidates_hybrid
)

from ml_engine.llm.llm_pipeline import analyze_candidate


print("\n========== LIVE FULL PIPELINE TEST ==========")

# Step 1: Run actual hybrid ranking
ranked_candidates = rank_candidates_hybrid(
    resume_folder="dataset/resumes",
    jd_path="dataset/job_descriptions/jd1.pdf"
)

if not ranked_candidates:
    raise RuntimeError("No candidates found.")

# Step 2: Select the highest-ranked candidate
candidate = ranked_candidates[0]

print("\nSelected candidate:", candidate["candidate"])
print("Resume:", candidate["resume_file"])
print("Hybrid score:", candidate["hybrid_score"])

# Step 3: Run actual LLM analysis
result = analyze_candidate(
    candidate["resume_data"],
    candidate["jd_data"],
    candidate
)

# Step 4: Check the result
print("\nLLM status:", result["llm_status"]["status"])

if result["llm_status"]["status"] == "fallback":

    print("LLM fallback reason:", result["llm_status"]["reason"])
    print("LIVE TEST FAILED: Python fallback was used.")

else:

    assert result["overall_explanation"]
    assert result["skill_gap_analysis"]["llm_explanation"]
    assert result["strength_analysis"]["llm_explanation"]

    assert result["evidence_validation"] is not None
    assert result["recommendation_quality"]["recommendation_list_valid"] is True
    assert result["recommendation_quality"]["overall_pass"] is True

    print("\nOverall explanation:")
    print(result["overall_explanation"])

    print("\nRecommendation quality:")
    print(result["recommendation_quality"]["overall_pass"])

    print("\nEvidence validation:")
    print(result["evidence_validation"])

    print("\nLIVE FULL PIPELINE TEST PASSED")
