
import json
from pathlib import Path


def save_bert_results(results, file_path):

    file_path = Path(file_path)

    # Create parent folder if it does not exist
    file_path.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    # Save results as JSON
    with open(file_path, "w", encoding="utf-8") as file:

        json.dump(
            results,
            file,
            indent=4,
            ensure_ascii=False
        )

    print(f"Results saved successfully: {file_path}")


def load_bert_results(file_path):

    file_path = Path(file_path)

    with open(file_path, "r", encoding="utf-8") as file:

        return json.load(file)
