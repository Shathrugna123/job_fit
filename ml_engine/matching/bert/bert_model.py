
from transformers import BertForSequenceClassification

MODEL_NAME = "google-bert/bert-base-uncased"

bert_model = BertForSequenceClassification.from_pretrained(
    MODEL_NAME,
    num_labels=2
)

print("BERT classification model loaded successfully.")
