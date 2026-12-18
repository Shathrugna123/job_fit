
from ml_engine.preprocessing.skill_normalizer import normalize_skills


def extract_preferred_skills(text):

    preferred_text = []
    inside_preferred_section = False

    preferred_keywords = [
        "preferred",
        "good to have",
        "nice to have",
        "added advantage",
        "optional"
    ]

    other_headings = [
        "required skills",
        "mandatory skills",
        "responsibilities",
        "requirements",
        "education",
        "qualifications"
    ]

    for line in text.splitlines():

        line = line.strip()

        if not line:
            continue

        lower_line = line.lower().strip(": ")

        if any(keyword in lower_line for keyword in preferred_keywords):
            inside_preferred_section = True

            # Also capture skills written on the same line as the heading.
            for keyword in preferred_keywords:
                if keyword in lower_line:
                    remaining = lower_line.split(keyword, 1)[1].strip(" :,-")
                    if remaining:
                        preferred_text.append(remaining)
                    break

            continue

        if any(heading in lower_line for heading in other_headings):
            inside_preferred_section = False
            continue

        if inside_preferred_section:
            preferred_text.append(line)

    return normalize_skills(" ".join(preferred_text))


if __name__ == "__main__":

    sample_text = """
    Required Skills:
    Python, Django, MySQL

    Good to have:
    AWS, Docker, Kubernetes
    """

    result = extract_preferred_skills(sample_text)

    print("Preferred Skills:", result)
