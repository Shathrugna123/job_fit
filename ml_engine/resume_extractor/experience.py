
def extract_experience(text):

    experience_info = {
        "job_title": None,
        "company": None,
        "duration": None,
        "responsibilities": []
    }

    lines = text.splitlines()

    for line in lines:

        line = line.strip()

        if not line:
            continue

        # Extract job title
        if "Developer" in line or "Engineer" in line:
            experience_info["job_title"] = line

        # Extract company
        elif "Technologies" in line or "Solutions" in line:
            experience_info["company"] = line

        # Extract duration
        elif "-" in line and any(month in line for month in [
            "Jan", "Feb", "Mar", "Apr", "May", "Jun",
            "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"
        ]):
            experience_info["duration"] = line

        # Extract responsibilities
        elif experience_info["job_title"] and experience_info["company"]:
            experience_info["responsibilities"].append(line)

    return experience_info


# Testing
resume_text = """
WORK EXPERIENCE

Python Developer
ABC Technologies
Jan 2025 - Dec 2025

Developed REST APIs using Django.
Worked with MySQL databases.
"""

result = extract_experience(resume_text)

print(result)
