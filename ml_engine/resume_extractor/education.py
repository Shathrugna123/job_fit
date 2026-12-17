
def extract_education(text):

    education_info = {
        "degree": None,
        "field": None,
        "college": None,
        "graduation_year": None,
        "cgpa": None
    }

    lines = text.splitlines()

    for line in lines:

        line = line.strip()

        # Degree extraction
        if "B.Tech" in line or "B.E." in line:
            education_info["degree"] = line

        elif "M.Tech" in line or "M.E." in line:
            education_info["degree"] = line

        # College extraction
        if "University" in line or "College" in line:
            education_info["college"] = line

        # Graduation year
        for word in line.split():
            if word.isdigit() and len(word) == 4:
                if 2000 <= int(word) <= 2035:
                    education_info["graduation_year"] = word

        # CGPA extraction
        if "CGPA:" in line.upper():
            education_info["cgpa"] = line.split(":")[-1].strip()

    return education_info


# Testing
resume_text = """
EDUCATION

B.Tech in Computer Science and Engineering
REVA University
2023 - 2027
CGPA: 8.2
"""

result = extract_education(resume_text)

print(result)
