
def extract_job_info(text):

    job_info = {
        "job_title": None,
        "role": None,
        "company": None,
        "location": None,
        "experience": None
    }

    lines = text.splitlines()

    for i, line in enumerate(lines):

        line = line.strip()
        cleaned_line = line.lstrip("•*- ").strip()
        lower_line = cleaned_line.lower()

        # Company
        if lower_line.startswith("company:"):
            job_info["company"] = cleaned_line.split(":", 1)[1].strip()

        elif (
            job_info["company"] is None
            and ("pvt ltd" in lower_line or "private limited" in lower_line)
        ):
            job_info["company"] = cleaned_line

        # Job title
        if lower_line.startswith("job description:"):
            job_info["job_title"] = cleaned_line.split(":", 1)[1].strip()

        elif lower_line.startswith("jd:"):
            title = cleaned_line.split(":", 1)[1].strip()

            j = i + 1
            while j < len(lines):
                next_line = lines[j].strip()

                if not next_line or next_line.startswith("•"):
                    break

                title += " " + next_line
                j += 1

            job_info["job_title"] = title

        # Role
        elif lower_line.startswith("role:") or lower_line.startswith("job roles:"):
            job_info["role"] = cleaned_line.split(":", 1)[1].strip()

        # Location
        elif lower_line.startswith("location:"):
            job_info["location"] = cleaned_line.split(":", 1)[1].strip()

        # Experience
        elif lower_line.startswith("experience:"):
            job_info["experience"] = cleaned_line.split(":", 1)[1].strip()

    return job_info


if __name__ == "__main__":

    sample_text = """
    Job Description: Specialist Programmer
    Company: Infosys
    Job Roles: Specialist Programmer L1/L2/L3 (Trainee)
    Location: Bengaluru
    """

    print(extract_job_info(sample_text))
