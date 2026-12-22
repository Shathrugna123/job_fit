
from ml_engine.matching.bert.bert_model import bert_model

print("\nBERT Model Test")

print("Model type:", type(bert_model).__name__)
print("Number of labels:", bert_model.config.num_labels)
print("Hidden size:", bert_model.config.hidden_size)

print("\nBERT model loaded successfully.")
