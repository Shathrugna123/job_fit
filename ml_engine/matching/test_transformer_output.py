from ml_engine.matching.transformer_candidate_ranking import rank_candidates
from ml_engine.matching.transformer_job_ranking import rank_jobs
from ml_engine.matching.semantic_output import save_semantic_results


# Candidate ranking output
candidate_results = rank_candidates(
    "dataset/resumes",
    "dataset/job_descriptions/jd1.pdf"
)

save_semantic_results(
    candidate_results,
    "dataset/results/transformer_candidate_results.json"
)


# Job ranking output
job_results = rank_jobs(
    "dataset/resumes/sample_resume.pdf",
    "dataset/job_descriptions"
)

save_semantic_results(
    job_results,
    "dataset/results/transformer_job_results.json"
)

print("\nTransformer JSON output completed.")