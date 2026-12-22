
from ml_engine.matching.bert.bert_candidate_ranking import (
    rank_candidates
)


# Rank all resumes against one job description
results = rank_candidates(
    resume_folder="dataset/resumes",
    jd_path="dataset/job_descriptions/jd1.pdf"
)


print("\n========== BERT CANDIDATE RANKING ==========")


if not results:
    print("No resume PDFs found.")

else:
    for index, candidate in enumerate(results, start=1):

        print(f"\nRank: {index}")

        print("Candidate:", candidate["candidate"])

        print("Resume:", candidate["resume_file"])

        print("Prediction:", candidate["prediction"])

        print(
            "Match probability:",
            candidate["match_probability"]
        )

        print(
            "Not match probability:",
            candidate["not_match_probability"]
        )

    print("\n========== RANKING COMPLETED ==========")
