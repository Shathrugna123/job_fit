
import spacy
from spacy.matcher import PhraseMatcher


# Load spaCy
nlp = spacy.load("en_core_web_sm")


# -----------------------------------------
# 1. SKILL TAXONOMY AND ALIASES
# -----------------------------------------

skill_catalog = {

    "Programming Languages": {
        "Python": ["python", "python programming"],
        "Java": ["java"],
        "C++": ["c++", "cpp"],
        "JavaScript": ["javascript", "js"],
        "C": ["c language"]
    },

    "Machine Learning": {
        "Machine Learning": ["machine learning", "ml"],
        "Deep Learning": ["deep learning", "dl"],
        "Natural Language Processing": [
            "natural language processing", "nlp"
        ],
        "Computer Vision": ["computer vision", "cv"],
        "Reinforcement Learning": ["reinforcement learning"],
    },

    "Frameworks and Libraries": {
        "Django": ["django"],
        "FastAPI": ["fastapi", "fast api"],
        "PyTorch": ["pytorch", "torch"],
        "TensorFlow": ["tensorflow"],
        "Scikit-learn": ["scikit-learn", "sklearn"],
        "spaCy": ["spacy"],
        "Hugging Face": ["hugging face", "huggingface"]
    },

    "Databases": {
        "MySQL": ["mysql"],
        "PostgreSQL": ["postgresql", "postgres"],
        "MongoDB": ["mongodb", "mongo"],
        "SQLite": ["sqlite"]
    },

    "Cloud and DevOps": {
        "Docker": ["docker"],
        "Kubernetes": ["kubernetes", "k8s"],
        "AWS": ["aws", "amazon web services"],
        "Git": ["git"],
        "GitHub": ["github"]
    }
}


# -----------------------------------------
# 2. CREATE SKILL MAPPINGS
# -----------------------------------------

alias_to_skill = {}
skill_categories = {}

for category, skills in skill_catalog.items():

    for canonical_name, aliases in skills.items():

        skill_categories[canonical_name] = category

        for alias in aliases:
            alias_to_skill[alias.lower()] = canonical_name


# -----------------------------------------
# 3. CREATE PHRASE MATCHER
# -----------------------------------------

matcher = PhraseMatcher(nlp.vocab, attr="LOWER")

patterns = [
    nlp.make_doc(alias)
    for alias in alias_to_skill
]

matcher.add("SKILLS", patterns)


# -----------------------------------------
# 4. EXTRACT SKILLS
# -----------------------------------------

def extract_skills(text):

    doc = nlp(text)

    matches = matcher(doc)

    candidates = []

    for match_id, start, end in matches:

        matched_text = doc[start:end].text.lower()

        canonical_name = alias_to_skill.get(matched_text)

        if canonical_name:
            candidates.append({
                "start": start,
                "end": end,
                "length": end - start,
                "skill": canonical_name
            })

    # Prefer longer matches when spans overlap
    candidates.sort(
        key=lambda item: (-item["length"], item["start"])
    )

    selected = []

    for candidate in candidates:

        overlaps = any(
            candidate["start"] < item["end"]
            and candidate["end"] > item["start"]
            for item in selected
        )

        if not overlaps:
            selected.append(candidate)

    # Restore original text order
    selected.sort(key=lambda item: item["start"])

    # Remove duplicate skills
    extracted_skills = []

    for item in selected:

        skill = item["skill"]

        if skill not in extracted_skills:
            extracted_skills.append(skill)

    return extracted_skills


# -----------------------------------------
# 5. SKILL CATEGORIZATION
# -----------------------------------------

def categorize_skills(extracted_skills):

    categorized = {}

    for skill in extracted_skills:

        category = skill_categories.get(
            skill, "Other"
        )

        if category not in categorized:
            categorized[category] = []

        categorized[category].append(skill)

    return categorized


# -----------------------------------------
# 6. TESTING
# -----------------------------------------

if __name__ == "__main__":

    resume_text = """
    I have experience in Python programming,
    Django, MySQL, ML, DL, NLP and PyTorch.

    I also know AWS, Docker, Kubernetes
    and PostgreSQL.
    """

    skills = extract_skills(resume_text)

    categorized = categorize_skills(skills)

    print("\nEXTRACTED SKILLS")
    print("----------------")

    print(skills)

    print("\nCATEGORIZED SKILLS")
    print("------------------")

    for category, values in categorized.items():
        print(category, ":", values)
