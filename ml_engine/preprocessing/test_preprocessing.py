from normalize import normalize
from tokenizer import tokenizer
from stopwords import remove_stopwords
from lemmatizer import lemmatizer

text = """
I am WORKING as a Python Developer.
I have 3 years of experience in developing applications.
"""

clean_text = normalize(text)
print("Normalized:", clean_text)

tokens = tokenizer(clean_text)
print("\nTokens:", tokens)

filtered_words = remove_stopwords(tokens)
print("\nFiltered:", filtered_words)

final_words = lemmatizer(filtered_words)
print("\nLemmatized:", final_words)