
def extract_responsibilities(text):

    responsibilities = []

    lines = text.splitlines()
    inside_responsibilities = False

    responsibility_headings = [
        "responsibilities",
        "roles and responsibilities",
        "job responsibilities",
        "duties",
        "job duties"
    ]

    other_headings = [
        "requirements",
        "qualifications",
        "education",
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

        if heading in responsibility_headings:
            inside_responsibilities = True
            continue

        if heading in other_headings:
            inside_responsibilities = False
            continue

        if inside_responsibilities:
            responsibilities.append(line)

    return responsibilities


if __name__ == "__main__":

    sample_text = """
    RESPONSIBILITIES
    Develop and maintain software applications.
    Write clean and reusable code.
    Debug and test applications.

    REQUIREMENTS
    Python programming knowledge.
    """

    result = extract_responsibilities(sample_text)

    print("Responsibilities:", result)
