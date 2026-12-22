
import torch

from transformers import BertForSequenceClassification

MODEL_PATH = "ml_engine/matching/bert/trained_model"

device = torch.device(
    "cuda" if torch.cuda.is_available() else "cpu"
)

bert_model = BertForSequenceClassification.from_pretrained(
    MODEL_PATH
)

bert_model.to(device)
bert_model.eval()


def classify_resume_jd(input_ids, attention_mask):

    input_ids = input_ids.unsqueeze(0).to(device)
    attention_mask = attention_mask.unsqueeze(0).to(device)

    with torch.no_grad():

        outputs = bert_model(
            input_ids=input_ids,
            attention_mask=attention_mask
        )

        probabilities = torch.softmax(
            outputs.logits,
            dim=1
        )

        predicted_class = torch.argmax(
            probabilities,
            dim=1
        ).item()

    return {
        "prediction": predicted_class,
        "prediction_label": (
            "Match" if predicted_class == 1
            else "Not Match"
        ),
        "match_probability": round(
            probabilities[0][1].item(), 4
        ),
        "not_match_probability": round(
            probabilities[0][0].item(), 4
        )
    }
