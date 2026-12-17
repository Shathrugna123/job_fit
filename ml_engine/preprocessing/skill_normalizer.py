
import csv
import spacy
from spacy.matcher import PhraseMatcher
from pathlib import Path


# 1. Load English tokenizer
nlp = spacy.blank("en")


# 2. Load skills from CSV
def load_skills():

    csv_path = Path(__file__).parent / "data" / "skills.csv"

    if not csv_path.exists():
        raise FileNotFoundError(f"Skills CSV not found: {csv_path}")

    skill_data = {}

    with open(csv_path, "r", encoding="utf-8-sig", newline="") as file:

        reader = csv.DictReader(file)

        # Check CSV headers
        if not reader.fieldnames:
            raise ValueError("CSV file is empty or missing headers.")

        reader.fieldnames = [
            name.strip() for name in reader.fieldnames
        ]

        print("CSV columns:", reader.fieldnames)

        required_columns = {"canonical_skill", "aliases"}

        if not required_columns.issubset(reader.fieldnames):
            raise ValueError(
                f"Missing required columns. Found: {reader.fieldnames}"
            )

        for row in reader:

            canonical = (row.get("canonical_skill") or "").strip()

            aliases_text = row.get("aliases") or ""

            aliases = aliases_text.split(";")

            if canonical:

                skill_data[canonical] = [canonical] + [
                    alias.strip()
                    for alias in aliases
                    if alias.strip()
                ]

    return skill_data


# 3. Build PhraseMatcher
def build_matcher():

    skill_data = load_skills()

    matcher = PhraseMatcher(nlp.vocab, attr="LOWER")

    for canonical, aliases in skill_data.items():

        patterns = [
            nlp.make_doc(alias)
            for alias in aliases
            if alias
        ]

        if patterns:
            matcher.add(canonical, patterns)

    return matcher


# 4. Build matcher once
matcher = build_matcher()


# 5. Extract and normalize skills
def normalize_skills(text):

    doc = nlp(text)

    matches = matcher(doc)

    normalized_skills = set()

    for match_id, start, end in matches:

        canonical_skill = nlp.vocab.strings[match_id]

        normalized_skills.add(canonical_skill)

    return sorted(normalized_skills)


# 6. Test the program
if __name__ == "__main__":

    sample = """
    I know ML, NLP, Py Torch, sklearn and PostgreSQL.
    I have experience in Deep Learning and JavaScript.
    I also know machine-learning and JS.
    """

    skills = normalize_skills(sample)

    print("\nExtracted and normalized skills:")

    for skill in skills:
        print(skill)

    print("\nTotal skills found:", len(skills))
