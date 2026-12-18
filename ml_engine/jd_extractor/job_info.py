
def extract_job_info(text):

    job_info = {
        "job_title": None,
        "role": None,
        "company": None,
        "location": None,
        "experience": None
    }

    lines = text.splitlines()

    for line in lines:

        line = line.strip()

        lower_line = line.lower()

        if "pvt ltd" in lower_line or "private limited" in lower_line:
            job_info["company"] = line

        elif lower_line.startswith("jd:"):
            job_info["job_title"] = line.split(":", 1)[1].strip()

        elif lower_line.startswith("role:"):
            job_info["role"] = line.split(":", 1)[1].strip()

        elif lower_line.startswith("location:"):
            job_info["location"] = line.split(":", 1)[1].strip()

        elif "experience" in lower_line:
            job_info["experience"] = line.split(":", 1)[-1].strip()

    return job_info


if __name__ == "__main__":

    sample_text = """
    BUFFERZERO BUSINESS SOLUTIONS PVT LTD

    JD: SAP ABAP Technical Developer
    Role: Software Trainee
    Location: Bengaluru
    Experience: 0-2 years
    """

    result = extract_job_info(sample_text)

    print(result)
