
from ml_engine.preprocessing.preprocess import preprocess_resume


def preprocess_jd(text):

    result = preprocess_resume(text)

    return {
        "clean_text": result["clean_text"],
        "tokens": result["tokens"],
        "lemmatized_tokens": result["lemmatized_tokens"],
        "skills": result["skills"]
    }


if __name__ == "__main__":

    from ml_engine.jd_extractor.jd_input import get_jd_path
    from ml_engine.jd_extractor.jd_text_extractor import extract_jd_text

    jd_path = get_jd_path()

    raw_text = extract_jd_text(jd_path)

    result = preprocess_jd(raw_text)

    print("\n========== PREPROCESSED JD ==========\n")
    print(result["clean_text"])

    print("\n========== EXTRACTED SKILLS ==========\n")
    print(result["skills"])
