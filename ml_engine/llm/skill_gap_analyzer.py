def analyze_skill_gaps(resume_data, jd_data):

    # Get skills from resume and job description
    resume_skills = resume_data.get("skills", [])

    required_skills = jd_data.get("required_skills", [])

    preferred_skills = jd_data.get("preferred_skills", [])

    # Normalize skill names for comparison
    resume_skill_set = {
        skill.strip().lower()
        for skill in resume_skills
        if isinstance(skill, str) and skill.strip()
    }

    required_skill_set = {
        skill.strip().lower()
        for skill in required_skills
        if isinstance(skill, str) and skill.strip()
    }

    preferred_skill_set = {
        skill.strip().lower()
        for skill in preferred_skills
        if isinstance(skill, str) and skill.strip()
    }

    # Compare required skills
    matched_required = [
        skill for skill in required_skills
        if isinstance(skill, str)
        and skill.strip().lower() in resume_skill_set
    ]

    missing_required = [
        skill for skill in required_skills
        if isinstance(skill, str)
        and skill.strip().lower() not in resume_skill_set
    ]

    # Compare preferred skills
    matched_preferred = [
        skill for skill in preferred_skills
        if isinstance(skill, str)
        and skill.strip().lower() in resume_skill_set
    ]

    missing_preferred = [
        skill for skill in preferred_skills
        if isinstance(skill, str)
        and skill.strip().lower() not in resume_skill_set
    ]

    # Calculate required skill coverage
    total_required = len(required_skill_set)

    matched_count = len(matched_required)

    if total_required > 0:
        coverage_percentage = round(
            (matched_count / total_required) * 100, 2
        )
    else:
        coverage_percentage = None

    return {
        "matched_required_skills": matched_required,
        "missing_required_skills": missing_required,
        "matched_preferred_skills": matched_preferred,
        "missing_preferred_skills": missing_preferred,
        "required_skill_coverage_percentage": coverage_percentage
    }
