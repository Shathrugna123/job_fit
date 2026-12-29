from ml_engine.matching.hybrid_candidate_ranking import (
    rank_candidates_hybrid
)


print("\n========== HYBRID RANKING TEST ==========")

results = rank_candidates_hybrid(
    resume_folder="dataset/resumes",
    jd_path="dataset/job_descriptions/jd1.pdf"
)

assert isinstance(results, list), "Results must be a list."
assert len(results) > 0, "No candidates were ranked."

required_fields = [
    "candidate",
    "resume_file",
    "tfidf_score",
    "bm25_score",
    "semantic_score",
    "transformer_score",
    "bert_score",
    "hybrid_score",
    "resume_data",
    "jd_data"
]

for index, candidate in enumerate(results):

    for field in required_fields:
        assert field in candidate, (
            f"Candidate {index + 1} missing field: {field}"
        )

    assert isinstance(candidate["hybrid_score"], (int, float))
    assert 0 <= candidate["hybrid_score"] <= 1

    assert isinstance(candidate["resume_data"], dict)
    assert isinstance(candidate["jd_data"], dict)

scores = [
    candidate["hybrid_score"]
    for candidate in results
]

assert scores == sorted(scores, reverse=True), (
    "Candidates are not sorted by descending hybrid score."
)

assert len({
    candidate["resume_file"]
    for candidate in results
}) == len(results), "Duplicate resume results found."

print("Candidates ranked:", len(results))
print("Required fields: PASSED")
print("Score range: PASSED")
print("Descending ranking order: PASSED")
print("Resume uniqueness: PASSED")
print("\nALL HYBRID RANKING TESTS PASSED")
