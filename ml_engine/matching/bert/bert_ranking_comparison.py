
from ml_engine.matching.structured_candidate_ranking import (
    rank_candidates as rank_semantic
)

from ml_engine.matching.transformer_candidate_ranking import (
    rank_candidates as rank_transformer
)

from ml_engine.matching.bert.bert_candidate_ranking import (
    rank_candidates as rank_bert
)


RESUME_FOLDER = "dataset/resumes"
JD_PATH = "dataset/job_descriptions/jd1.pdf"


# Day 8: Semantic matching
semantic_results = rank_semantic(
    RESUME_FOLDER,
    JD_PATH
)


# Day 9: Section-based Transformer matching
transformer_results = rank_transformer(
    RESUME_FOLDER,
    JD_PATH
)


# Day 10: Fine-tuned BERT classification
bert_results = rank_bert(
    RESUME_FOLDER,
    JD_PATH
)


# Convert rankings into dictionaries using resume filename
semantic_ranks = {
    item["candidate"] + ".pdf": rank
    for rank, item in enumerate(semantic_results, start=1)
}

transformer_ranks = {
    item["resume_file"]: rank
    for rank, item in enumerate(transformer_results, start=1)
}

bert_ranks = {
    item["resume_file"]: rank
    for rank, item in enumerate(bert_results, start=1)
}


print("\n========== RANKING ALGORITHM COMPARISON ==========")

print(
    f"\n{'Resume':<40}"
    f"{'Semantic':<12}"
    f"{'Transformer':<14}"
    f"{'BERT':<8}"
)

print("-" * 74)


for item in bert_results:

    resume = item["resume_file"]

    print(
        f"{resume:<40}"
        f"{semantic_ranks.get(resume, '-')} "
        f"{'':<8}"
        f"{transformer_ranks.get(resume, '-')} "
        f"{'':<10}"
        f"{bert_ranks.get(resume, '-')}"
    )


print("\n========== COMPARISON COMPLETED ==========")
