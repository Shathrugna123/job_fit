
from ml_engine.matching.hybrid_candidate_ranking import (
    rank_candidates_hybrid
)


results = rank_candidates_hybrid(
    resume_folder="dataset/resumes",
    jd_path="dataset/job_descriptions/jd1.pdf"
)


print("\n========== HYBRID CANDIDATE RANKING ==========")


if not results:
    print("No resumes found.")

else:

    for index, candidate in enumerate(results, start=1):

        print(f"\nRank: {index}")

        print("Candidate:", candidate["candidate"])

        print("Resume:", candidate["resume_file"])

        print("TF-IDF:", candidate["tfidf_score"])

        print("BM25:", candidate["bm25_score"])

        print("Semantic:", candidate["semantic_score"])

        print("Transformer:", candidate["transformer_score"])

        print("BERT:", candidate["bert_score"])

        print("Final Hybrid Score:", candidate["hybrid_score"])


print("\n========== RANKING COMPLETED ==========")
