
from pathlib import Path

from ml_engine.resume_parser.pdf_extractor import extract_pdf
from ml_engine.jd_extractor.jd_text_extractor import extract_jd_text

from ml_engine.matching.tfidf_matcher import (
    generate_tfidf_vectors,
    calculate_similarity
)

from ml_engine.matching.bm25_matcher import (
    create_bm25_index,
    search_documents
)

from ml_engine.matching.structured_candidate_ranking import (
    rank_candidates as rank_semantic
)

from ml_engine.matching.transformer_candidate_ranking import (
    rank_candidates as rank_transformer
)

from ml_engine.matching.bert.bert_candidate_ranking import (
    rank_candidates as rank_bert
)

from ml_engine.matching.hybrid_candidate_ranking import (
    rank_candidates_hybrid
)


RESUME_FOLDER = Path("dataset/resumes")
JD_PATH = Path("dataset/job_descriptions/jd1.pdf")


# Extract JD
jd_text = extract_jd_text(JD_PATH)


# Collect resumes
resume_files = sorted(RESUME_FOLDER.glob("*.pdf"))

resume_texts = [
    extract_pdf(path)
    for path in resume_files
]


# 1. TF-IDF ranking
tfidf_results = []

for path, resume_text in zip(resume_files, resume_texts):

    vectors, _ = generate_tfidf_vectors(
        resume_text,
        jd_text
    )

    score = calculate_similarity(vectors)

    tfidf_results.append({
        "resume_file": path.name,
        "score": score
    })

tfidf_results.sort(
    key=lambda item: item["score"],
    reverse=True
)


# 2. BM25 ranking
bm25, tokenized_documents = create_bm25_index(
    resume_texts
)

bm25_results = search_documents(
    bm25,
    tokenized_documents,
    jd_text,
    top_n=len(resume_files)
)

bm25_ranks = {
    resume_files[index].name: rank
    for rank, (index, score) in enumerate(
        bm25_results,
        start=1
    )
}


# 3. Semantic ranking
semantic_results = rank_semantic(
    str(RESUME_FOLDER),
    str(JD_PATH)
)

semantic_ranks = {
    item["candidate"] + ".pdf": rank
    for rank, item in enumerate(
        semantic_results,
        start=1
    )
}


# 4. Transformer ranking
transformer_results = rank_transformer(
    str(RESUME_FOLDER),
    str(JD_PATH)
)

transformer_ranks = {
    item["resume_file"]: rank
    for rank, item in enumerate(
        transformer_results,
        start=1
    )
}


# 5. BERT ranking
bert_results = rank_bert(
    str(RESUME_FOLDER),
    str(JD_PATH)
)

bert_ranks = {
    item["resume_file"]: rank
    for rank, item in enumerate(
        bert_results,
        start=1
    )
}


# 6. Hybrid ranking
hybrid_results = rank_candidates_hybrid(
    str(RESUME_FOLDER),
    str(JD_PATH)
)

hybrid_ranks = {
    item["resume_file"]: rank
    for rank, item in enumerate(
        hybrid_results,
        start=1
    )
}


# Print comparison
print("\n========== SIX ALGORITHM COMPARISON ==========")

print(
    f"\n{'Resume':<40}"
    f"{'TF-IDF':<9}"
    f"{'BM25':<8}"
    f"{'Semantic':<10}"
    f"{'Trans.':<9}"
    f"{'BERT':<7}"
    f"{'Hybrid':<8}"
)

print("-" * 91)


for path in resume_files:

    filename = path.name

    print(
        f"{filename:<40}"
        f"{next((i + 1 for i, x in enumerate(tfidf_results) if x['resume_file'] == filename), '-')!s:<9}"
        f"{bm25_ranks.get(filename, '-')!s:<8}"
        f"{semantic_ranks.get(filename, '-')!s:<10}"
        f"{transformer_ranks.get(filename, '-')!s:<9}"
        f"{bert_ranks.get(filename, '-')!s:<7}"
        f"{hybrid_ranks.get(filename, '-')!s:<8}"
    )


print("\n========== COMPARISON COMPLETED ==========")
