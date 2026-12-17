from ml_engine.preprocessing.normalize import normalize
from ml_engine.preprocessing.tokenizer import tokenizer
from ml_engine.preprocessing.stopwords import remove_stopwords
from ml_engine.preprocessing.lemmatizer import lemmatizer
from ml_engine.preprocessing.punctuation import clean_punctuation
from ml_engine.preprocessing.skill_normalizer import normalize_skills


def preprocess_resume(text):

    # Step 1: Normalize text
    clean_text = normalize(text)

    # Step 2: Remove unnecessary punctuation
    clean_text = clean_punctuation(clean_text)

    # Step 3: Tokenize
    tokens = tokenizer(clean_text)

    # Step 4: Remove stopwords
    filtered_tokens = remove_stopwords(tokens)

    # Step 5: Lemmatize
    lemmatized_tokens = lemmatizer(filtered_tokens)

    # Step 6: Extract normalized skills
    skills = normalize_skills(clean_text)

    return {
        "clean_text": clean_text,
        "tokens": tokens,
        "filtered_tokens": filtered_tokens,
        "lemmatized_tokens": lemmatized_tokens,
        "skills": skills
    }


if __name__ == "__main__":

    sample_resume = """
    I am working as a Python Developer.
    I have experience in Machine Learning,
    Deep Learning, PyTorch, Django and MySQL.
    """

    result = preprocess_resume(sample_resume)

    for key, value in result.items():
        print(f"\n{key}:")
        print(value)
