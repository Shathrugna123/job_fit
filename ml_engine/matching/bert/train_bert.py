
from pathlib import Path

import pandas as pd
import torch

from torch.utils.data import DataLoader
from sklearn.model_selection import train_test_split

from ml_engine.matching.bert.bert_dataset import ResumeJDDataset
from ml_engine.matching.bert.bert_model import bert_model


# Configuration
CSV_PATH = "dataset/bert/jobfit_bert_training_dataset.csv"
MODEL_SAVE_PATH = "dataset/bert/trained_model"

BATCH_SIZE = 2
EPOCHS = 1
LEARNING_RATE = 2e-5


# Load dataset
data = pd.read_csv(CSV_PATH)

# Split by unique resume to reduce resume leakage
unique_resumes = data[
    ["resume_text", "resume_role_family"]
].drop_duplicates()

train_resumes, val_resumes = train_test_split(
    unique_resumes,
    test_size=0.25,
    random_state=42,
    stratify=unique_resumes["resume_role_family"]
)

train_texts = set(train_resumes["resume_text"])
val_texts = set(val_resumes["resume_text"])

# Create separate CSV files for the splits
train_data = data[data["resume_text"].isin(train_texts)].copy()
val_data = data[data["resume_text"].isin(val_texts)].copy()

Path("dataset/bert").mkdir(parents=True, exist_ok=True)

train_data.to_csv(
    "dataset/bert/train.csv",
    index=False
)

val_data.to_csv(
    "dataset/bert/validation.csv",
    index=False
)

# Create PyTorch datasets
train_dataset = ResumeJDDataset(
    "dataset/bert/train.csv"
)

val_dataset = ResumeJDDataset(
    "dataset/bert/validation.csv"
)

train_loader = DataLoader(
    train_dataset,
    batch_size=BATCH_SIZE,
    shuffle=True
)

val_loader = DataLoader(
    val_dataset,
    batch_size=BATCH_SIZE
)

# CPU training
device = torch.device("cpu")
bert_model.to(device)

optimizer = torch.optim.AdamW(
    bert_model.parameters(),
    lr=LEARNING_RATE
)

# Training
print("\nStarting BERT training...")

for epoch in range(EPOCHS):

    bert_model.train()

    total_loss = 0

    for batch in train_loader:

        input_ids = batch["input_ids"].to(device)
        attention_mask = batch["attention_mask"].to(device)
        labels = batch["labels"].to(device)

        optimizer.zero_grad()

        outputs = bert_model(
            input_ids=input_ids,
            attention_mask=attention_mask,
            labels=labels
        )

        loss = outputs.loss

        loss.backward()

        optimizer.step()

        total_loss += loss.item()

    average_loss = total_loss / len(train_loader)

    print(
        f"Epoch {epoch + 1}/{EPOCHS} "
        f"- Training Loss: {average_loss:.4f}"
    )

# Validation
bert_model.eval()

correct = 0
total = 0

with torch.no_grad():

    for batch in val_loader:

        input_ids = batch["input_ids"].to(device)
        attention_mask = batch["attention_mask"].to(device)
        labels = batch["labels"].to(device)

        outputs = bert_model(
            input_ids=input_ids,
            attention_mask=attention_mask
        )

        predictions = torch.argmax(
            outputs.logits,
            dim=1
        )

        correct += (predictions == labels).sum().item()
        total += labels.size(0)

accuracy = correct / total

print("\nValidation Accuracy:", round(accuracy, 4))

# Save trained model
bert_model.save_pretrained(MODEL_SAVE_PATH)

print("\nBERT model saved to:", MODEL_SAVE_PATH)
