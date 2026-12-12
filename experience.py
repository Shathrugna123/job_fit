
def experience(clean_text):

    experience_info = {
        "company": [],
        "job_title": None,
        "duration": None,
        "responsibilities": []
    }

    lines = clean_text.splitlines()

    for line in lines:

        line = line.strip()

        if not line:
            continue

        # Extract job title
        if "developer" in line.lower() or "engineer" in line.lower():
            experience_info["job_title"] = line

        # Extract company
        elif "technologies" in line.lower() or "solutions" in line.lower():
            experience_info["company"].append(line)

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
if __name__ == "__main__":

    resume_text = """
    WORK EXPERIENCE

    Python Developer
    ABC Technologies
    Jan 2025 - Dec 2025

    Developed REST APIs using Django.
    Worked with MySQL databases.
    """

    result = experience(resume_text)

    print("\nEXPERIENCE INFORMATION")
    print("----------------------")

    for key, value in result.items():
        print(f"{key}: {value}")
