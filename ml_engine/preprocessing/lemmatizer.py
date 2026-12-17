
from nltk.stem import WordNetLemmatizer

def lemmatizer(filtered_words):

    lemmatizer = WordNetLemmatizer()

    lemmatized_words = []

    for word in filtered_words:

        result = lemmatizer.lemmatize(word.lower(), pos="v")

        lemmatized_words.append(result)

    return lemmatized_words
