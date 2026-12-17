
def extract_experience(text):

    experience_info = {
        "job_title": None,
        "company": None,
        "duration": None,
        "responsibilities": []
    }

    lines = text.splitlines()

    inside_experience = False

    experience_headings = [
        "experience",
        "work experience",
        "professional experience",
        "internship experience"
    ]

    other_headings = [
        "education",
        "projects",
        "technical skills",
        "research publication",
        "certifications",
        "achievements"
    ]

    for line in lines:

        line = line.strip()

        if not line:
            continue

        heading = line.lower()

        if heading in experience_headings:
            inside_experience = True
            continue

        if heading in other_headings:
            inside_experience = False
            continue

        if not inside_experience:
            continue

        if "Developer" in line or "Engineer" in line:
            experience_info["job_title"] = line

        elif "Technologies" in line or "Solutions" in line:
            experience_info["company"] = line

        else:
            experience_info["responsibilities"].append(line)

    return experience_info
if __name__ == "__main__":

    resume_text = """
    EDUCATION
    B.E. in Computer Science

    PROJECTS
    AI Traffic Detection System

    """

    result = extract_experience(resume_text)

    print("Experience:", result)