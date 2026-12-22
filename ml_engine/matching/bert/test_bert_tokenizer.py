
from ml_engine.matching.bert.bert_tokenizer import (
    tokenize_resume_jd
)

resume_text = """
I know Python, Django, Machine Learning and PyTorch.
I have experience building machine learning projects.
"""

jd_text = """
We need a Python developer with Django,
Machine Learning and PyTorch knowledge.
"""

encoding = tokenize_resume_jd(
    resume_text,
    jd_text
)

print("\nBERT Tokenizer Test")

print("Input IDs shape:", encoding["input_ids"].shape)
print("Attention Mask shape:", encoding["attention_mask"].shape)

print("\nTokens:")
print(
    encoding["input_ids"][0][:30].tolist()
)

print("\nDecoded text:")
print(
    encoding["input_ids"][0].tolist()
)

print("\nTokenization completed.")
