from ml_engine.matching.structured_candidate_ranking import (
    rank_candidates as day8_rank_candidates
)

from ml_engine.matching.transformer_candidate_ranking import (
    rank_candidates as day9_rank_candidates
)


resume_folder = "dataset/resumes"
jd_path = "dataset/job_descriptions/jd1.pdf"


# Day 8 ranking
day8_results = day8_rank_candidates(
    resume_folder,
    jd_path
)


# Day 9 ranking
day9_results = day9_rank_candidates(
    resume_folder,
    jd_path
)


print("\n========== DAY 8 vs DAY 9 ==========")

print("\nDay 8 Candidate Ranking:")

for index, candidate in enumerate(day8_results, start=1):
    print(index, candidate)


print("\nDay 9 Candidate Ranking:")

for index, candidate in enumerate(day9_results, start=1):
    print(index, candidate)