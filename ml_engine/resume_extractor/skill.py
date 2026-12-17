
import spacy
from spacy.matcher import PhraseMatcher

nlp = spacy.load("en_core_web_sm")

# Sample skill dataset
skills = [
    "Python",
    "Java",
    "C++",
    "Machine Learning",
    "Deep Learning",
    "Natural Language Processing",
    "Django",
    "FastAPI",
    "MySQL",
    "PostgreSQL",
    "PyTorch",
    "TensorFlow",
    "Docker",
    "Kubernetes"
]

# Create PhraseMatcher
matcher = PhraseMatcher(nlp.vocab, attr="LOWER")

# Convert skills into spaCy patterns
patterns = [nlp.make_doc(skill) for skill in skills]

matcher.add("SKILLS", patterns)


def extract_skills(text):

    doc = nlp(text)

    matches = matcher(doc)

    extracted_skills = []

    for match_id, start, end in matches:

        skill = doc[start:end].text

        if skill not in extracted_skills:
            extracted_skills.append(skill)

    return extracted_skills


# Test
resume_text = """
I have experience in Python, Django, MySQL,
Machine Learning, Deep Learning and PyTorch.
"""

result = extract_skills(resume_text)

print("Extracted Skills:", result)
how to get it from csv