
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

        if not line:
            continue

        lower_line = line.lower()

        # 1. Extract degree and field
        if any(degree in lower_line for degree in [
            "b.tech", "b.e.", "b.e ", "m.tech", "m.e."
        ]):

            education_info["degree"] = line

            if "—" in line:
                education_info["field"] = line.split("—", 1)[1].strip()

            elif " in " in lower_line:
                education_info["field"] = line.split(" in ", 1)[1].strip()

        # 2. Extract college name
        if "university" in lower_line or "college" in lower_line:

            college = line.split("|")[0].strip()

            education_info["college"] = college

        # 3. Extract graduation year
        if any(char.isdigit() for char in line):

            for word in line.replace("–", " ").replace("-", " ").split():

                if word.isdigit() and len(word) == 4:

                    year = int(word)

                    if 2000 <= year <= 2035:
                        education_info["graduation_year"] = word

        # 4. Extract CGPA
        if "cgpa" in lower_line:

            if ":" in line:
                education_info["cgpa"] = line.split(":", 1)[1].strip()

    return education_info


# Testing
if __name__ == "__main__":

    resume_text = """
    EDUCATION

    B.E. in Computer Science and Engineering — Artificial Intelligence & Machine Learning
    REVA University | 2023–2026
    """

    result = extract_education(resume_text)

    print("Education:", result)
