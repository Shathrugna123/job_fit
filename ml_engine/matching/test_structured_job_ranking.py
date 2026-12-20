
import json

from ml_engine.matching.structured_job_ranking import rank_jobs

results = rank_jobs(
    resume_path="dataset/resumes/sample_resume.pdf",
    jd_folder="dataset/job_descriptions"
)

print("\n========== STRUCTURED JOB RANKING ==========\n")

print(json.dumps(results, indent=4, ensure_ascii=False))
