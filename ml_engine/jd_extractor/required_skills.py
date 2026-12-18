
from ml_engine.preprocessing.skill_normalizer import normalize_skills


def extract_required_skills(text):
    return normalize_skills(text)


if __name__ == "__main__":

    sample_text = """
    Required Skills:
    Python, Django, MySQL, Machine Learning,
    PyTorch and TensorFlow.
    """

    result = extract_required_skills(sample_text)

    print("Required Skills:", result)
