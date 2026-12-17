
import csv
import spacy
from spacy.matcher import PhraseMatcher
from pathlib import Path


# Load English tokenizer
nlp = spacy.blank("en")


def load_skills():

    csv_path = Path(__file__).parent / "data" / "skills.csv"

    skill_data = {}

    with open(csv_path, "r", encoding="utf-8") as file:

        reader = csv.DictReader(file)

        for row in reader:

            canonical = row["canonical_skill"]

            aliases = row["aliases"].split(";")

            skill_data[canonical] = [canonical] + aliases

    return skill_data


def build_matcher():

    skill_data = load_skills()

    matcher = PhraseMatcher(nlp.vocab, attr="LOWER")

    for canonical, aliases in skill_data.items():

        patterns = [nlp.make_doc(alias.strip()) for alias in aliases if alias.strip()]

        matcher.add(canonical, patterns)

    return matcher


def normalize_skills(text):

    matcher = build_matcher()

    doc = nlp(text)

    matches = matcher(doc)

    normalized_skills = set()

    for match_id, start, end in matches:

        skill = nlp.vocab.strings[match_id]

        normalized_skills.add(skill)

    return sorted(normalized_skills)


if __name__ == "__main__":

    sample = """
    I know ML, NLP, Py Torch, sklearn and PostgreSQL.
    I have experience in Deep Learning and JavaScript.
    """

    skills = normalize_skills(sample)

    print("Extracted and normalized skills:")

    for skill in skills:
        print(skill)
