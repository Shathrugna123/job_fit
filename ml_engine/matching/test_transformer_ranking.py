from ml_engine.matching.transformer_candidate_ranking import (
    rank_candidates
)

results = rank_candidates(
    "dataset/resumes",
    "dataset/job_descriptions/jd1.pdf"
)

print("\nTransformer Candidate Ranking")

for index, candidate in enumerate(results, start=1):

    print(f"\nRank: {index}")
    print("Candidate:", candidate["candidate"])
    print("Resume:", candidate["resume_file"])
    print("Section scores:", candidate["section_scores"])
    print("Transformer score:", candidate["transformer_score"])