
def extract_jd_sections(text):

    sections = {
        "job_details": [],
        "skills": [],
        "responsibilities": [],
        "requirements": [],
        "education": [],
        "compensation": []
    }

    current_section = "job_details"

    section_keywords = {
        "skills": ["skills", "technical skills", "required skills"],
        "responsibilities": ["responsibilities", "job duties", "roles and responsibilities"],
        "requirements": ["requirements", "eligibility", "experience"],
        "education": ["education", "qualification", "qualifications"],
        "compensation": ["salary", "compensation", "ctc", "benefits"]
    }

    for line in text.splitlines():

        line = line.strip()

        if not line:
            continue

        heading = line.lower().strip(": ")

        matched = False

        for section, keywords in section_keywords.items():

            if heading in keywords:
                current_section = section
                matched = True
                break

        if not matched:
            sections[current_section].append(line)

    return sections


if __name__ == "__main__":

    sample_text = """
    Job Details
    Software Trainee

    Skills
    Python, Django, SQL

    Responsibilities
    Develop backend applications

    Education
    B.Tech in Computer Science

    Compensation
    CTC: 4 LPA
    """

    result = extract_jd_sections(sample_text)

    for section, content in result.items():
        print(f"\n{section}:")
        print(content)
