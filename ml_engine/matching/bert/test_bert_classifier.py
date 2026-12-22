
from ml_engine.matching.bert.bert_dataset import ResumeJDDataset

from ml_engine.matching.bert.bert_classifier import (
    classify_resume_jd
)


dataset = ResumeJDDataset(
    "dataset/bert/jobfit_bert_training_dataset.csv"
)

sample = dataset[0]

result = classify_resume_jd(
    sample["input_ids"],
    sample["attention_mask"]
)

print("\nBERT Classifier Test")

print("Actual label:", sample["labels"].item())

print("Predicted class:", result["prediction"])

print("Match probability:", result["match_probability"])

print("Not match probability:", result["not_match_probability"])
