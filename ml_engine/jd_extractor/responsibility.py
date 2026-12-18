
def extract_responsibilities(text):

    responsibilities = []

    lines = text.splitlines()
    inside_responsibilities = False
    current_responsibility = ""

    responsibility_headings = [
        "roles and responsibilities",
        "responsibilities",
        "job responsibilities",
        "job duties"
    ]

    other_headings = [
        "technical skills",
        "skills and competencies",
        "additional competencies",
        "assessment process",
        "qualifications",
        "education",
        "candidate expectations"
    ]

    for line in lines:

        line = line.strip()

        if not line:
            continue

        cleaned_line = line.lstrip("•*- ").strip()
        heading = cleaned_line.lower().strip("0123456789. :")

        if any(keyword in heading for keyword in responsibility_headings):
            inside_responsibilities = True
            continue

        if any(keyword in heading for keyword in other_headings):
            inside_responsibilities = False

            if current_responsibility:
                responsibilities.append(current_responsibility)
                current_responsibility = ""

            continue

        if not inside_responsibilities:
            continue

        # Start a new responsibility when a bullet is present.
        if line.startswith("•"):

            if current_responsibility:
                responsibilities.append(current_responsibility)

            current_responsibility = cleaned_line

        else:

            if current_responsibility:
                current_responsibility += " " + cleaned_line
            else:
                current_responsibility = cleaned_line

    if current_responsibility:
        responsibilities.append(current_responsibility)

    return responsibilities


if __name__ == "__main__":

    sample_text = """
    3. Roles and Responsibilities

    • Design, develop, test, and maintain scalable full-stack applications using modern
      programming languages, frameworks, and development practices.

    • Apply artificial intelligence tools and techniques to improve software development
      productivity, code quality, and engineering efficiency.

    4. Technical Skills and Competencies

    Python, Java and SQL.
    """

    result = extract_responsibilities(sample_text)

    for item in result:
        print(item)
