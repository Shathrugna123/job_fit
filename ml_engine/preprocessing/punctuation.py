
import re

def clean_punctuation(text):

    # Remove repeated exclamation and question marks
    text = re.sub(r"[!?]+", "", text)

    # Remove commas and semicolons
    text = text.replace(",", " ")
    text = text.replace(";", " ")

    # Remove extra spaces
    text = " ".join(text.split())

    return text


sample = "I know Python, Django; and Machine Learning!!!"

print(clean_punctuation(sample))
