
from ml_engine.preprocessing.skill_normalizer import normalize_skills


def extract_projects(text):

    projects = []
    lines = text.splitlines()

    inside_projects = False
    current_project = None

    section_headings = [
        "research publication",
        "education",
        "experience",
        "work experience",
        "certifications",
        "achievements"
    ]

    for line in lines:

        line = line.strip()

        if not line:
            continue

        # Start project section
        if line.upper() == "PROJECTS":
            inside_projects = True
            continue

        # Stop at next section
        if inside_projects and line.lower() in section_headings:
            break

        if not inside_projects:
            continue

        # Detect numbered project headings
        if line[0].isdigit() and "." in line:

            current_project = {
                "project_name": line.split(".", 1)[1].strip(),
                "description": "",
                "technologies": [],
                "github": None
            }

            projects.append(current_project)

        elif current_project:

            if current_project["description"]:
                current_project["description"] += " " + line
            else:
                current_project["description"] = line

    # Extract technologies from each project description
    for project in projects:

        project["technologies"] = normalize_skills(
            project["project_name"] + " " + project["description"]
        )

    return projects


# Testing
if __name__ == "__main__":

    resume_text = """
    PROJECTS

    1. AI-Powered Road Traffic Intelligence System
    Built a YOLO11n vehicle detection pipeline.
    Integrated ByteTrack.
    Developed a Streamlit dashboard using Python and OpenCV.

    2. Industrial Vision Intelligence System
    Developed an anomaly detection system using ResNet18 and PyTorch.

    RESEARCH PUBLICATION
    AI-Based Plant Disease Detection
    """

    result = extract_projects(resume_text)

    for project in result:
        print(project)
