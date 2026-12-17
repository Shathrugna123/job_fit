
from ml_engine.preprocessing.skill_normalizer import normalize_skills


def extract_skills(text):
    return normalize_skills(text)


# Testing
if __name__ == "__main__":

    resume_text = """
    I have experience in Python, Django, MySQL,
    Machine Learning, Deep Learning and PyTorch.
    """

    result = extract_skills(resume_text)

    print("Extracted Skills:", result)
