
def extract_internships(text):
    internships = []

    lines = text.splitlines()
    inside_internships = False

    internship_headings = [
        "internships",
        "internship experience",
        "internship"
    ]

    other_headings = [
        "education",
        "experience",
        "work experience",
        "projects",
        "certifications",
        "publications",
        "research publication",
        "achievements",
        "technical skills"
    ]

    for line in lines:
        line = line.strip()

        if not line:
            continue

        heading = line.lower().rstrip(":")

        if heading in internship_headings:
            inside_internships = True
            continue

        if heading in other_headings:
            inside_internships = False
            continue

        if inside_internships:
            internships.append(line)

    return internships


if __name__ == "__main__":
    sample_text = """
    INTERNSHIPS
    Python Developer Intern - ABC Technologies
    Worked on Django backend development.

    PROJECTS
    AI Resume Analyzer
    """

    print(extract_internships(sample_text))
