
def education_detail(cleaned_text):

    education_details = {
        "degree": [],
        "university": None,
        "graduation_year": None,
        "cgpa": None,
        "courses": []
    }

    lines = cleaned_text.splitlines()

    degree_keywords = [
        "bachelor", "b.sc", "b.a", "b.e", "b.tech",
        "master", "m.sc", "m.a", "m.e", "m.tech",
        "phd", "doctorate", "bca", "mca"
    ]

    university_keywords = [
        "university", "college", "institute"
    ]

    course_keywords = [
        "course:", "courses:", "subjects:"
    ]

    for line in lines:

        line = line.strip()
        line_lower = line.lower()

        if not line:
            continue

        # Degree extraction
        if any(keyword in line_lower for keyword in degree_keywords):
            education_details["degree"].append(line)

        # University extraction
        elif any(keyword in line_lower for keyword in university_keywords):
            education_details["university"] = line

        # CGPA extraction
        elif any(keyword in line_lower for keyword in ["cgpa", "gpa"]):
            education_details["cgpa"] = line

        # Courses extraction
        elif any(keyword in line_lower for keyword in course_keywords):
            education_details["courses"].append(line)

        # Graduation year extraction
        for word in line.split():
            if word.isdigit() and len(word) == 4:
                year = int(word)

                if 1950 <= year <= 2035:
                    education_details["graduation_year"] = word

    return education_details


if __name__ == "__main__":

    sample_text = """
    B.Tech in Computer Science and Engineering
    REVA University
    Graduation Year: 2027
    CGPA: 8.2
    Courses: Machine Learning, Deep Learning, NLP
    """

    result = education_detail(sample_text)

    for key, value in result.items():
        print(f"{key}: {value}")
