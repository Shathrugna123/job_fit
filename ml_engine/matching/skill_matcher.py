
def compare_skills(resume_skills, jd_required_skills):

    resume_map = {
        skill.strip().casefold(): skill.strip()
        for skill in resume_skills
    }

    jd_map = {
        skill.strip().casefold(): skill.strip()
        for skill in jd_required_skills
    }

    matched_keys = resume_map.keys() & jd_map.keys()
    missing_keys = jd_map.keys() - resume_map.keys()

    matched_skills = sorted(
        [resume_map[key] for key in matched_keys],
        key=str.casefold
    )

    missing_skills = sorted(
        [jd_map[key] for key in missing_keys],
        key=str.casefold
    )

    return {
        "matched_skills": matched_skills,
        "missing_skills": missing_skills
    }
if __name__ == "__main__":

    resume_skills = [
        "Python",
        "Django",
        "MySQL",
        "Machine Learning",
        "PyTorch"
    ]

    jd_required_skills = [
        "Python",
        "Django",
        "PostgreSQL",
        "PyTorch",
        "Java"
    ]

    result = compare_skills(
        resume_skills,
        jd_required_skills
    )

    print(result)