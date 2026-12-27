def analyze_strengths_weaknesses(resume_data, jd_data):

    resume_skills = resume_data.get("skills", [])
    required_skills = jd_data.get("required_skills", [])
    preferred_skills = jd_data.get("preferred_skills", [])

    # Normalize skills for comparison
    resume_skill_set = {
        skill.strip().lower()
        for skill in resume_skills
        if isinstance(skill, str) and skill.strip()
    }

    # Identify matched required skills
    matched_required = [
        skill for skill in required_skills
        if isinstance(skill, str)
        and skill.strip().lower() in resume_skill_set
    ]

    # Identify missing required skills
    missing_required = [
        skill for skill in required_skills
        if isinstance(skill, str)
        and skill.strip().lower() not in resume_skill_set
    ]

    # Identify matched preferred skills
    matched_preferred = [
        skill for skill in preferred_skills
        if isinstance(skill, str)
        and skill.strip().lower() in resume_skill_set
    ]

    # Identify missing preferred skills
    missing_preferred = [
        skill for skill in preferred_skills
        if isinstance(skill, str)
        and skill.strip().lower() not in resume_skill_set
    ]

    # Collect available resume evidence
    experience = resume_data.get("experience", [])
    projects = resume_data.get("projects", [])
    education = resume_data.get("education", [])
    certifications = resume_data.get("certifications", [])

    strengths = []
    weaknesses = []

    if matched_required:
        strengths.append({
            "category": "Required skills",
            "evidence": matched_required
        })

    if matched_preferred:
        strengths.append({
            "category": "Preferred skills",
            "evidence": matched_preferred
        })

    if projects:
        strengths.append({
            "category": "Projects",
            "evidence": projects
        })

    if experience:
        strengths.append({
            "category": "Experience",
            "evidence": experience
        })

    if education:
        strengths.append({
            "category": "Education",
            "evidence": education
        })

    if certifications:
        strengths.append({
            "category": "Certifications",
            "evidence": certifications
        })

    if missing_required:
        weaknesses.append({
            "category": "Missing required skill evidence",
            "evidence": missing_required
        })

    if missing_preferred:
        weaknesses.append({
            "category": "Missing preferred skill evidence",
            "evidence": missing_preferred
        })

    if not experience:
        weaknesses.append({
            "category": "Experience information",
            "evidence": "No experience information provided"
        })

    if not projects:
        weaknesses.append({
            "category": "Project information",
            "evidence": "No project information provided"
        })

    return {
        "strengths": strengths,
        "weaknesses": weaknesses
    }
