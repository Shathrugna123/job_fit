
def extract_publications(text):
    publications = []

    lines = text.splitlines()
    inside_publications = False

    publication_headings = [
        "publications",
        "research publication",
        "research publications",
        "papers"
    ]

    other_headings = [
        "education",
        "experience",
        "work experience",
        "projects",
        "certifications",
        "achievements",
        "technical skills"
    ]

    for line in lines:
        line = line.strip()

        if not line:
            continue

        heading = line.lower().rstrip(":")

        if heading in publication_headings:
            inside_publications = True
            continue

        if heading in other_headings:
            inside_publications = False
            continue

        if inside_publications:
            publications.append(line)

    return publications


if __name__ == "__main__":
    sample_text = """
    PUBLICATIONS
    AI-Based Plant Disease Detection
    Deep Learning for Image Classification

    PROJECTS
    AI Resume Analyzer
    """

    print(extract_publications(sample_text))
