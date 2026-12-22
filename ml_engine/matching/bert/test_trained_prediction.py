
from ml_engine.matching.bert.bert_tokenizer import (
    tokenize_resume_jd
)

from ml_engine.matching.bert.bert_classifier import (
    classify_resume_jd
)


resume_text = """
Python developer with experience in Django,
REST APIs, PostgreSQL and machine learning.
Built backend applications using Python.
"""

jd_text = """
We are looking for a Python Django developer.
Required skills include Python, Django,
REST APIs and PostgreSQL.
"""


encoding = tokenize_resume_jd(
    resume_text,
    jd_text
)

result = classify_resume_jd(
    encoding["input_ids"].squeeze(0),
    encoding["attention_mask"].squeeze(0)
)


print("\nTrained BERT Prediction")

print("Prediction:", result["prediction_label"])

print("Match probability:", result["match_probability"])

print("Not match probability:", result["not_match_probability"])
