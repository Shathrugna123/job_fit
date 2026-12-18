
def extract_qualifications(text):

    qualifications = []
    lines = text.splitlines()

    qualification_labels = [
        "education:",
        "qualification:",
        "qualifications:",
        "pass-out year:",
        "graduation requirement:",
        "eligibility:",
        "academic requirements:"
    ]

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
        "technical skills",
        "skills and competencies",
        "additional competencies",
        "assessment process",
        "candidate expectations"
    ]

    inside_qualifications = False

    for line in lines:

        line = line.strip()

        if not line:
            continue

        cleaned_line = line.lstrip("•*- ").strip()
        lower_line = cleaned_line.lower()

        matched = False

        # Handle inline labels
        for label in qualification_labels:

            if lower_line.startswith(label):

                value = cleaned_line.split(":", 1)[1].strip()

                if value:
                    qualifications.append(value)

                inside_qualifications = True
                matched = True
                break

        if matched:
            continue

        # Handle section headings
        heading = lower_line.strip("0123456789. :")

        if heading in qualification_headings:
            inside_qualifications = True
            continue

        if any(keyword in heading for keyword in other_headings):
            inside_qualifications = False
            continue

        # Handle continuation lines
        if inside_qualifications:

            if line.startswith("•"):
                continue

            if qualifications:
                qualifications[-1] += " " + cleaned_line
            else:
                qualifications.append(cleaned_line)

    return qualifications


if __name__ == "__main__":

    sample_text = """
    • Education: 10+2+4 or 10+3+3
      Any technical background is acceptable.
    • Pass-out Year: Only candidates who graduated before 2023 and 2024
    • Graduation Requirement: Must have completed graduation
    """

    print(extract_qualifications(sample_text))
