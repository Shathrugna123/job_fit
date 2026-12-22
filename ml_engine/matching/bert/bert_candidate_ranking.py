
from pathlib import Path

from ml_engine.resume_parser.pdf_extractor import extract_pdf
from ml_engine.resume_extractor.structured_output import create_resume_output

from ml_engine.jd_extractor.jd_text_extractor import extract_jd_text

from ml_engine.matching.bert.bert_tokenizer import (
    tokenize_resume_jd
)

from ml_engine.matching.bert.bert_classifier import (
    classify_resume_jd
)


def rank_candidates(resume_folder, jd_path):

    resume_folder = Path(resume_folder)
    jd_path = Path(jd_path)

    # Extract job description
    jd_text = extract_jd_text(jd_path)

    results = []

    # Process all resume PDFs
    for resume_path in resume_folder.glob("*.pdf"):

        resume_text = extract_pdf(resume_path)

        resume_data = create_resume_output(resume_text)

        # Tokenize resume and JD together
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
            "candidate": resume_data.get("candidate"),
            "resume_file": resume_path.name,
            "prediction": prediction["prediction_label"],
            "match_probability": prediction["match_probability"],
            "not_match_probability": prediction["not_match_probability"]
        })

    # Rank by match probability
    results.sort(
        key=lambda item: item["match_probability"],
        reverse=True
    )

    return results
