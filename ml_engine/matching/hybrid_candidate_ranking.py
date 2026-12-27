
from pathlib import Path

from ml_engine.resume_parser.pdf_extractor import extract_pdf
from ml_engine.resume_extractor.structured_output import create_resume_output

from ml_engine.jd_extractor.jd_text_extractor import extract_jd_text
from ml_engine.jd_extractor.structured_output import create_jd_output

from ml_engine.matching.tfidf_matcher import (
    generate_tfidf_vectors,
    calculate_similarity
)

from ml_engine.matching.bm25_matcher import (
    create_bm25_index,
    search_documents
)

from ml_engine.matching.structured_semantic_matcher import (
    calculate_structured_similarity
)

from ml_engine.matching.transformer_pipeline import (
    calculate_transformer_match
)

from ml_engine.matching.bert.bert_tokenizer import (
    tokenize_resume_jd
)

from ml_engine.matching.bert.bert_classifier import (
    classify_resume_jd
)

from ml_engine.matching.hybrid_scorer import (
    normalize_scores,
    calculate_hybrid_score
)


def rank_candidates_hybrid(resume_folder, jd_path):

    resume_folder = Path(resume_folder)
    jd_path = Path(jd_path)

    # Extract job description
    jd_text = extract_jd_text(jd_path)
    jd_data = create_jd_output(jd_text)

    candidates = []

    # Extract all resume PDFs
    for resume_path in resume_folder.glob("*.pdf"):

        resume_text = extract_pdf(resume_path)
        resume_data = create_resume_output(resume_text)

        candidates.append({
            "resume_path": resume_path,
            "resume_text": resume_text,
            "resume_data": resume_data
        })

    if not candidates:
        return []

    # BM25 retrieval across all resumes
    resume_texts = [
        candidate["resume_text"]
        for candidate in candidates
    ]

    bm25, tokenized_documents = create_bm25_index(
        resume_texts
    )

    bm25_results = search_documents(
        bm25,
        tokenized_documents,
        jd_text,
        top_n=len(candidates)
    )

    bm25_scores = {
        index: float(score)
        for index, score in bm25_results
    }

    results = []

    # Calculate matching scores
    for index, candidate in enumerate(candidates):

        resume_text = candidate["resume_text"]
        resume_data = candidate["resume_data"]

        # 1. TF-IDF
        vectors, vectorizer = generate_tfidf_vectors(
            resume_text,
            jd_text
        )

        tfidf_score = calculate_similarity(vectors)

        # 2. Semantic matching
        semantic_score = calculate_structured_similarity(
            resume_data,
            jd_data
        )

        # 3. Transformer matching
        transformer_results = calculate_transformer_match(
            resume_data,
            jd_data
        )

        transformer_score = transformer_results[
            "transformer_score"
        ]

        # 4. BERT classification
        encoding = tokenize_resume_jd(
            resume_text,
            jd_text
        )

        bert_results = classify_resume_jd(
            encoding["input_ids"].squeeze(0),
            encoding["attention_mask"].squeeze(0)
        )

        bert_score = bert_results["match_probability"]

        results.append({
            "candidate": resume_data.get("candidate"),
            "resume_file": candidate["resume_path"].name,

            # Preserve structured data for LLM analysis
            "resume_data": resume_data,
            "jd_data": jd_data,

            "tfidf_score": tfidf_score,
            "bm25_score": bm25_scores.get(index, 0.0),
            "semantic_score": semantic_score,
            "transformer_score": transformer_score,
            "bert_score": bert_score
        })

    # Normalize scores across candidates
    score_keys = [
        "tfidf_score",
        "bm25_score",
        "semantic_score",
        "transformer_score",
        "bert_score"
    ]

    for key in score_keys:

        normalized_scores = normalize_scores([
            item[key] for item in results
        ])

        for item, score in zip(results, normalized_scores):
            item[f"normalized_{key}"] = score

    # Calculate final hybrid score
    for item in results:

        item["hybrid_score"] = calculate_hybrid_score(
            item["normalized_tfidf_score"],
            item["normalized_bm25_score"],
            item["normalized_semantic_score"],
            item["normalized_transformer_score"],
            item["normalized_bert_score"]
        )

    # Sort candidates by hybrid score
    results.sort(
        key=lambda item: item["hybrid_score"],
        reverse=True
    )

    return results
