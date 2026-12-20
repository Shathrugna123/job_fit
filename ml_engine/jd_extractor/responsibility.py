
def extract_responsibilities(text):

    responsibilities = []

    lines = text.splitlines()

    inside_responsibilities = False
    current_responsibility = ""

    responsibility_headings = [
        "roles and responsibilities",
        "responsibilities",
        "job responsibilities",
        "job duties",
        "key responsibilities",
        "what you will do",
        "what you'll do",
        "role and responsibilities"
    ]

    other_headings = [
        "technical skills",
        "skills and competencies",
        "additional competencies",
        "assessment process",
        "qualifications",
        "education",
        "candidate expectations",
        "required skills",
        "preferred skills",
        "job details",
        "role",
        "technology",
        "location",
        "salary",
        "ctc"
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
