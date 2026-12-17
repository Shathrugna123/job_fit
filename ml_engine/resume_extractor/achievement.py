
def extract_achievements(text):
    achievements = []

    lines = text.splitlines()
    inside_achievements = False

    achievement_headings = [
        "achievements",
        "awards",
        "honors",
        "honours"
    ]

    other_headings = [
        "education",
        "experience",
        "work experience",
        "projects",
        "certifications",
        "publications",
        "research publication",
        "technical skills"
    ]

    for line in lines:
        line = line.strip()

        if not line:
            continue

        heading = line.lower().rstrip(":")

        if heading in achievement_headings:
            inside_achievements = True
            continue

        if heading in other_headings:
            inside_achievements = False
            continue

        if inside_achievements:
            achievements.append(line)

    return achievements


if __name__ == "__main__":
    sample_text = """
    ACHIEVEMENTS
    First Prize in College Hackathon
    Winner of Coding Competition

    PROJECTS
    AI Resume Analyzer
    """

    print(extract_achievements(sample_text))
