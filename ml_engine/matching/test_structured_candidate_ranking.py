
import json

from ml_engine.matching.structured_candidate_ranking import (
    rank_candidates
)

results = rank_candidates(
    resume_folder="dataset/resumes",
    jd_path=r"C:\Users\shath\Downloads\jd1.pdf"
)

print("\n========== STRUCTURED CANDIDATE RANKING ==========\n")

print(json.dumps(results, indent=4, ensure_ascii=False))
