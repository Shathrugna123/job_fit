
def extract_qualifications(text):

    qualifications = []

    lines = text.splitlines()
    inside_qualifications = False

    qualification_headings = [
        "qualifications",
        "qualification",
        "education",
        "educational requirements",
        "eligibility",
        "academic requirements"
    ]

    other_headings = [
        "responsibilities",
        "roles and responsibilities",
        "skills",
        "required skills",
        "preferred skills",
        "compensation",
        "benefits"
    ]

    for line in lines:

        line = line.strip()

        if not line:
            continue

        heading = line.lower().rstrip(": ")

        if heading in qualification_headings:
            inside_qualifications = True
            continue

        if heading in other_headings:
            inside_qualifications = False
            continue

        if inside_qualifications:
            qualifications.append(line)

    return qualifications


if __name__ == "__main__":

    sample_text = """
    EDUCATION
    B.Tech in Computer Science.
    Must have completed graduation.

    SKILLS
    Python and Django.
    """

    result = extract_qualifications(sample_text)

    print("Qualifications:", result)
