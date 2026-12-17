
def extract_projects(text):

    projects = []
    current_project = None

    lines = text.splitlines()

    for line in lines:

        line = line.strip()

        if not line:
            continue

        # Identify project name
        if line.startswith("PROJECTS"):
            continue

        if line.startswith("Technologies:"):
            if current_project:
                current_project["technologies"] = [
                    skill.strip()
                    for skill in line.split(":", 1)[1].split(",")
                ]

        elif line.startswith("GitHub:"):
            if current_project:
                current_project["github"] = line.split(":", 1)[1].strip()

        elif current_project is None or (
            current_project["description"] and
            current_project["technologies"] is not None
        ):
            current_project = {
                "project_name": line,
                "description": "",
                "technologies": None,
                "github": None
            }

            projects.append(current_project)

        elif current_project:
            if current_project["description"]:
                current_project["description"] += " " + line
            else:
                current_project["description"] = line

    return projects


# Testing
resume_text = """
PROJECTS

JobFit AI
An intelligent recruitment platform that analyzes resumes.
Technologies: Python, Django, spaCy, PostgreSQL
GitHub: github.com/example/jobfit

Traffic Detection System
Detects vehicles using YOLO and OpenCV.
Technologies: Python, YOLO, OpenCV
"""

result = extract_projects(resume_text)

print(result)
