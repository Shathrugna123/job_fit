
import torch

from ml_engine.matching.bert.bert_model import bert_model


def classify_resume_jd(input_ids, attention_mask):

    bert_model.eval()

    with torch.no_grad():

        outputs = bert_model(
            input_ids=input_ids.unsqueeze(0),
            attention_mask=attention_mask.unsqueeze(0)
        )

        logits = outputs.logits

        probabilities = torch.softmax(logits, dim=1)

        predicted_class = torch.argmax(
            probabilities,
            dim=1
        ).item()

    return {
        "prediction": predicted_class,
        "match_probability": round(
            probabilities[0][1].item(), 4
        ),
        "not_match_probability": round(
            probabilities[0][0].item(), 4
        )
    }
