
from nltk.tokenize import word_tokenize
def tokenizer(clean_lines):
    tokens = word_tokenize(clean_lines)
    return tokens