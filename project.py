
# project.py

def project(clean_text):

    projects = []
    current_project = None
    previous_line_blank = False

    # Resume section headings
    section_headings = {
        "EDUCATION",
        "WORK EXPERIENCE",
        "EXPERIENCE",
        "SKILLS",
        "CERTIFICATIONS",
        "ACHIEVEMENTS",
        "PUBLICATIONS",
        "PERSONAL DETAILS",
        "PERSONAL INFORMATION",
        "INTERNSHIPS"
    }

    def create_project(name):
        return {
            "project_name": name,
            "description": [],
            "technologies": [],
            "github": None
        }

    def clean_bullet(line):
        bullet_symbols = ["•", "-", "*", "▪", "●"]

        for symbol in bullet_symbols:
            if line.startswith(symbol):
                line = line[len(symbol):].strip()
                break

        return line

    lines = clean_text.splitlines()

    # Identify PROJECTS section
    in_projects_section = False

    for line in lines:

        line = line.strip()

        if not line:
            previous_line_blank = True
            continue

        heading = line.rstrip(":").strip().upper()

        if heading in {"PROJECTS", "PERSONAL PROJECTS", "ACADEMIC PROJECTS"}:
            in_projects_section = True
            previous_line_blank = False
            continue

        if in_projects_section and heading in section_headings:
            break

        if not in_projects_section:
            continue

        # Extract technologies
        if line.lower().startswith("technologies:"):
            if current_project:
                values = line.split(":", 1)[1]

                current_project["technologies"] = [
                    skill.strip()
                    for skill in values.split(",")
                    if skill.strip()
                ]

            previous_line_blank = False
            continue

        # Extract GitHub
        if line.lower().startswith("github:"):
            if current_project:
                current_project["github"] = line.split(":", 1)[1].strip()

            previous_line_blank = False
            continue

        # Extract explicit description
        if line.lower().startswith("description:"):
            if current_project:
                description = line.split(":", 1)[1].strip()

                if description:
                    current_project["description"].append(description)

            previous_line_blank = False
            continue

        # Remove bullet symbols
        line = clean_bullet(line)

        if not line:
            continue

        # Start a new project
        if current_project is None or previous_line_blank:

            current_project = create_project(line)
            projects.append(current_project)

        else:
            # Add description
            current_project["description"].append(line)

        previous_line_blank = False

    # Convert description lists into strings
    for item in projects:
        item["description"] = " ".join(item["description"])

    return projects


# Testing
if __name__ == "__main__":

    resume_text = """
    PROJECTS

    JobFit AI
    Developed an intelligent recruitment platform.
    Extracts resume information and matches candidates with jobs.
    Technologies: Python, NLP, Django, PostgreSQL
    GitHub: https://github.com/user/jobfit

    Traffic Intelligence System
    Built a vehicle detection and tracking system.
    Detects and tracks vehicles using computer vision.
    Technologies: Python, YOLO, OpenCV
    GitHub: https://github.com/user/traffic

    EDUCATION

    B.Tech Computer Science
    REVA University
    """

    result = project(resume_text)

    for index, item in enumerate(result, start=1):
        print(f"\nPROJECT {index}")
        print("--------------------")

        for key, value in item.items():
            print(f"{key}: {value}")
