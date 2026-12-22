
from pathlib import Path

from ml_engine.resume_parser.pdf_extractor import extract_pdf
from ml_engine.jd_extractor.jd_text_extractor import extract_jd_text

from ml_engine.matching.bert.bert_tokenizer import (
    tokenize_resume_jd
)

from ml_engine.matching.bert.bert_classifier import (
    classify_resume_jd
)


def rank_jobs(resume_path, jd_folder):

    resume_path = Path(resume_path)
    jd_folder = Path(jd_folder)

    # Extract resume text
    resume_text = extract_pdf(resume_path)

    results = []

    # Process all job description PDFs
    for jd_path in jd_folder.glob("*.pdf"):

        jd_text = extract_jd_text(jd_path)

        # Tokenize resume and job description
        encoding = tokenize_resume_jd(
            resume_text,
            jd_text
        )

        # Predict match
        prediction = classify_resume_jd(
            encoding["input_ids"].squeeze(0),
            encoding["attention_mask"].squeeze(0)
        )

        results.append({
            "job_description": jd_path.name,
            "prediction": prediction["prediction_label"],
            "match_probability": prediction["match_probability"],
            "not_match_probability": prediction["not_match_probability"]
        })

    # Rank jobs by match probability
    results.sort(
        key=lambda item: item["match_probability"],
        reverse=True
    )

    return results
