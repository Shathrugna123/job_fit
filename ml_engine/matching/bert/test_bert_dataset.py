
from ml_engine.matching.bert.bert_dataset import ResumeJDDataset

dataset = ResumeJDDataset(
    "dataset/bert/jobfit_bert_training_dataset.csv"
)

print("\nBERT Dataset Test")

print("Total examples:", len(dataset))

sample = dataset[0]

print("\nInput IDs shape:", sample["input_ids"].shape)
print("Attention Mask shape:", sample["attention_mask"].shape)
print("Label:", sample["labels"].item())

print("\nDataset loaded successfully.")
