from ml_engine.matching.transformer_job_ranking import rank_jobs

results = rank_jobs(
    "dataset/resumes/sample_resume.pdf",
    "dataset/job_descriptions"
)

print("\nTransformer Job Ranking")

for index, job in enumerate(results, start=1):

    print(f"\nRank: {index}")
    print("Job title:", job["job_title"])
    print("Company:", job["company"])
    print("JD file:", job["jd_file"])
    print("Section scores:", job["section_scores"])
    print("Transformer score:", job["transformer_score"])