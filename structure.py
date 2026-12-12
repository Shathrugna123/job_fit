
from education_detail import education_detail
from experience import experience
from skill import extract_skills, categorize_skills
from project import project
from person_detail import collect_personal_details


def resume_output(clean_text):

    # Extract skills once
    extracted_skills = extract_skills(clean_text)

    # Categorize extracted skills
    categorized_skills = categorize_skills(extracted_skills)

    resume_data = {

        "personal_details": collect_personal_details(clean_text),

        "education_details": education_detail(clean_text),

        "experience_details": experience(clean_text),

        "skills": {
            "extracted": extracted_skills,
            "categorized": categorized_skills
        },

        "projects": project(clean_text)

    }

    return resume_data


# Testing
if __name__ == "__main__":

    sample_text = """
    Dhiru

    Email: dhiru@gmail.com
    Phone: 9448594327

    EDUCATION

    B.Tech Computer Science
    REVA University
    Graduation Year: 2027
    CGPA: 8.2

    WORK EXPERIENCE

    Python Developer
    ABC Technologies
    Jan 2025 - Dec 2025

    Developed REST APIs using Django.
    Worked with MySQL databases.

    SKILLS

    Python, Django, MySQL, Machine Learning, PyTorch

    PROJECTS

    JobFit AI
    Built an intelligent recruitment platform.
    Technologies: Python, Django, NLP
    GitHub: https://github.com/user/jobfit
    """

    result = resume_output(sample_text)

