
from transformers import BertTokenizer

MODEL_NAME = "google-bert/bert-base-uncased"

tokenizer = BertTokenizer.from_pretrained(MODEL_NAME)


def tokenize_resume_jd(resume_text, jd_text):

    encoding = tokenizer(
        resume_text,
        jd_text,
        padding="max_length",
        truncation=True,
        max_length=512,
        return_tensors="pt"
    )

    return encoding
