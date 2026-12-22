from transformers import (
    BertForSequenceClassification,
    BertTokenizer
)

MODEL_PATH = "ml_engine/matching/bert/trained_model"

tokenizer = BertTokenizer.from_pretrained(MODEL_PATH)

model = BertForSequenceClassification.from_pretrained(
    MODEL_PATH
)

print("Trained BERT model loaded successfully.")
print("Number of labels:", model.config.num_labels)
print("Hidden size:", model.config.hidden_size)