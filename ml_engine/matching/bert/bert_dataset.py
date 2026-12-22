
import pandas as pd
import torch

from torch.utils.data import Dataset

from ml_engine.matching.bert.bert_tokenizer import (
    tokenize_resume_jd
)


class ResumeJDDataset(Dataset):

    def __init__(self, csv_path):

        self.data = pd.read_csv(csv_path)

    def __len__(self):

        return len(self.data)

    def __getitem__(self, index):

        row = self.data.iloc[index]

        resume_text = str(row["resume_text"])
        jd_text = str(row["jd_text"])
        label = int(row["label"])

        encoding = tokenize_resume_jd(
            resume_text,
            jd_text
        )

        return {
            "input_ids": encoding["input_ids"].squeeze(0),
            "attention_mask": encoding["attention_mask"].squeeze(0),
            "labels": torch.tensor(label, dtype=torch.long)
        }
