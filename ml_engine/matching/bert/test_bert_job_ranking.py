
from ml_engine.matching.bert.bert_job_ranking import (
    rank_jobs
)


# Rank all job descriptions against one resume
results = rank_jobs(
    resume_path="dataset/resumes/sample_resume.pdf",
    jd_folder="dataset/job_descriptions"
)


print("\n========== BERT JOB RANKING ==========")


if not results:
    print("No job description PDFs found.")

else:
    for index, job in enumerate(results, start=1):

        print(f"\nRank: {index}")

        print("Job Description:", job["job_description"])

        print("Prediction:", job["prediction"])

        print(
            "Match probability:",
            job["match_probability"]
        )

        print(
            "Not match probability:",
            job["not_match_probability"]
        )

    print("\n========== RANKING COMPLETED ==========")
