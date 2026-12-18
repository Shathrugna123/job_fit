
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
def calculate_similarity(tfidf_matrix):

    similarity = cosine_similarity(
        tfidf_matrix[0:1],
        tfidf_matrix[1:2]
    )

    return round(float(similarity[0][0]), 4)


def generate_tfidf_vectors(resume_text, jd_text):

    documents = [resume_text, jd_text]

    vectorizer = TfidfVectorizer(
        stop_words="english",
        ngram_range=(1, 2)
    )

    tfidf_matrix = vectorizer.fit_transform(documents)

    return tfidf_matrix, vectorizer


if __name__ == "__main__":

    resume_text = """
    Python developer with experience in Django,
    machine learning, SQL and REST APIs.
    """

    jd_text = """
    Looking for a Python developer with Django,
    SQL and backend development experience.
    """

    vectors, vectorizer = generate_tfidf_vectors(
        resume_text,
        jd_text
    )

    print("TF-IDF Matrix:")
    print(vectors.toarray())

    print("\nFeature Names:")
    print(vectorizer.get_feature_names_out())

    score = calculate_similarity(vectors)

    print("\nCosine Similarity:")
    print(score)
