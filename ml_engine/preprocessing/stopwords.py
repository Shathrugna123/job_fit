
from nltk.corpus import stopwords as nltk_stopwords

def remove_stopwords(tokens):

    stop_words = set(nltk_stopwords.words("english"))

    # Preserve important negation words
    important_words = {"not", "no", "without"}

    stop_words -= important_words

    filtered_words = []

    for word in tokens:
        if word.lower() not in stop_words:
            filtered_words.append(word)

    return filtered_words
