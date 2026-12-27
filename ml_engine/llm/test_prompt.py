
from ml_engine.llm.llm_client import OpenRouterClient

from ml_engine.llm.prompt_templates import (
    SYSTEM_PROMPT,
    build_analysis_prompt
)

from ml_engine.llm.structured_output import (
    parse_llm_json,
    validate_llm_output
)


resume_data = {
    "skills": ["Python", "Django", "PostgreSQL"],
    "experience": [],
    "projects": ["JobFit AI"]
}

jd_data = {
    "job_info": {"title": "Python Backend Developer"},
    "required_skills": ["Python", "Django", "Docker", "PostgreSQL"],
    "preferred_skills": ["AWS"]
}

ranking_data = {
    "hybrid_score": 0.85
}


prompt = build_analysis_prompt(
    resume_data,
    jd_data,
    ranking_data
)


client = OpenRouterClient()

response = client.generate_response(
    SYSTEM_PROMPT + "\n\n" + prompt
)


print("\n========== RAW LLM RESPONSE ==========\n")
print(response)


result = parse_llm_json(response)

validate_llm_output(result)


print("\n========== VALIDATED JOBFIT AI JSON ==========\n")

import json

print(json.dumps(result, indent=4, ensure_ascii=False))

print("\nJSON validation successful!")
