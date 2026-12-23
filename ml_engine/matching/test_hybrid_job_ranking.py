
from ml_engine.matching.hybrid_job_ranking import (
    rank_jobs_hybrid
)


results = rank_jobs_hybrid(
    resume_path="dataset/resumes/sample_resume.pdf",
    jd_folder="dataset/job_descriptions"
)


print("\n========== HYBRID JOB RANKING ==========")


if not results:
    print("No job descriptions found.")

else:

    for index, job in enumerate(results, start=1):

        print(f"\nRank: {index}")

        print("Job Description:", job["job_description"])

        print("TF-IDF:", job["tfidf_score"])

        print("BM25:", job["bm25_score"])

        print("Semantic:", job["semantic_score"])

        print("Transformer:", job["transformer_score"])

        print("BERT:", job["bert_score"])

        print("Final Hybrid Score:", job["hybrid_score"])


print("\n========== RANKING COMPLETED ==========")
