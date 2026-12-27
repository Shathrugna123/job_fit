import re


def normalize_text(value):

    if not isinstance(value, str):
        return ""

    value = value.lower().strip()

    value = re.sub(r"\s+", " ", value)

    value = re.sub(
        r"^[^\w]+|[^\w]+$",
        "",
        value
    )

    return value


def collect_resume_evidence(resume_data):

    categories = [
        "skills",
        "education",
        "experience",
        "projects",
        "certifications"
    ]

    evidence = {
        category: set()
        for category in categories
    }

    for category in categories:

        values = resume_data.get(category, [])

        if not isinstance(values, list):
            continue

        for item in values:

            if isinstance(item, str):

                normalized = normalize_text(item)

                if normalized:
                    evidence[category].add(normalized)

            elif isinstance(item, dict):

                for value in item.values():

                    if isinstance(value, str):

                        normalized = normalize_text(value)

                        if normalized:
                            evidence[category].add(normalized)

    return evidence


def validate_evidence_item(item, category, evidence):

    normalized_item = normalize_text(item)

    if not normalized_item:
        return False

    return normalized_item in evidence.get(category, set())


def validate_candidate_evidence(claims, resume_data):

    evidence = collect_resume_evidence(resume_data)

    results = {}

    for category, items in claims.items():

        if not isinstance(items, list):

            results[category] = {
                "supported": [],
                "unsupported": [items]
            }

            continue

        if category not in evidence:

            results[category] = {
                "supported": [],
                "unsupported": items
            }

            continue

        supported = []
        unsupported = []

        for item in items:

            if validate_evidence_item(
                item,
                category,
                evidence
            ):
                supported.append(item)

            else:
                unsupported.append(item)

        results[category] = {
            "supported": supported,
            "unsupported": unsupported
        }

    return results
