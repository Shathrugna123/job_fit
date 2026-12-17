
def extract_certifications(text):
    certifications = []

    lines = text.splitlines()
    inside_certifications = False

    certification_headings = [
        "certifications",
        "certificates",
        "professional certifications"
    ]

    other_headings = [
        "education",
        "experience",
        "work experience",
        "projects",
        "achievements",
        "research publication",
        "publications",
        "technical skills"
    ]

    for line in lines:
        line = line.strip()

        if not line:
            continue

        heading = line.lower().rstrip(":")

        if heading in certification_headings:
            inside_certifications = True
            continue

        if heading in other_headings:
            inside_certifications = False
            continue

        if inside_certifications:
            certifications.append(line)

    return certifications


if __name__ == "__main__":
    sample_text = """
    CERTIFICATIONS
    AWS Cloud Practitioner
    Python Programming Certificate

    PROJECTS
    AI Resume Analyzer
    """

    print(extract_certifications(sample_text))
