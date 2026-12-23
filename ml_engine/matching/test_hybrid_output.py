
from ml_engine.matching.hybrid_candidate_ranking import (
    rank_candidates_hybrid
)

from ml_engine.matching.hybrid_job_ranking import (
    rank_jobs_hybrid
)

from ml_engine.matching.bert.bert_output import (
    save_bert_results
)


# 1. Hybrid candidate ranking
candidate_results = rank_candidates_hybrid(
    resume_folder="dataset/resumes",
    jd_path="dataset/job_descriptions/jd1.pdf"
)


# 2. Hybrid job ranking
job_results = rank_jobs_hybrid(
    resume_path="dataset/resumes/sample_resume.pdf",
    jd_folder="dataset/job_descriptions"
)


# 3. Save candidate results
save_bert_results(
    candidate_results,
    "dataset/results/hybrid_candidate_results.json"
)


# 4. Save job results
save_bert_results(
    job_results,
    "dataset/results/hybrid_job_results.json"
)


print("\n========== HYBRID JSON OUTPUT COMPLETED ==========")
