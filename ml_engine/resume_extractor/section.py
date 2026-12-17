
section_headings = {
    "education": [
        "education",
        "academic qualifications"
    ],

    "skills": [
        "skills",
        "technical skills"
    ],

    "experience": [
        "experience",
        "work experience"
    ],

    "projects": [
        "projects",
        "personal projects"
    ],

    "certifications": [
        "certifications",
        "certificates",
        "professional certifications"
    ],

    "achievements": [
        "achievements",
        "accomplishments",
        "awards"
    ],

    "publications": [
        "publications",
        "research publications",
        "papers"
    ],

    "internships": [
        "internships",
        "internship experience"
    ]
}


def identify_section(line):
    heading = line.strip().lower()

    for section, headings in section_headings.items():
        if heading in headings:
            return section

    return None


# Testing
print(identify_section("EDUCATION"))
print(identify_section("Technical Skills"))
print(identify_section("Work Experience"))
print(identify_section("Personal Projects"))
print(identify_section("Certifications"))
print(identify_section("Achievements"))
print(identify_section("Publications"))
print(identify_section("Internships"))
print(identify_section("Python Developer"))
