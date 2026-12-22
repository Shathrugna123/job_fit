
from ml_engine.matching.bert.bert_job_ranking import (
    rank_jobs
)

from ml_engine.matching.bert.bert_output import (
    save_bert_results
)


# Rank jobs against one resume
results = rank_jobs(
    resume_path="dataset/resumes/sample_resume.pdf",
    jd_folder="dataset/job_descriptions"
)


print("\n========== BERT JOB RANKING ==========")

for index, job in enumerate(results, start=1):

    print(f"\nRank: {index}")
    print("Job Description:", job["job_description"])
    print("Prediction:", job["prediction"])
    print("Match probability:", job["match_probability"])
    print("Not match probability:", job["not_match_probability"])


# Save results to JSON
save_bert_results(
    results,
    "dataset/results/bert_job_results.json"
)
