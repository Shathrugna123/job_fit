
import json

from ml_engine.jd_extractor.jd_input import get_jd_path
from ml_engine.jd_extractor.jd_text_extractor import extract_jd_text
from ml_engine.jd_extractor.jd_preprocessing import preprocess_jd

from ml_engine.jd_extractor.job_info import extract_job_info
from ml_engine.jd_extractor.required_skills import extract_required_skills
from ml_engine.jd_extractor.preferred_skills import extract_preferred_skills
from ml_engine.jd_extractor.responsibility import extract_responsibilities
from ml_engine.jd_extractor.qualification import extract_qualifications


def create_jd_output(text):

    jd_data = {
        "job_info": extract_job_info(text),

        "required_skills": extract_required_skills(text),

        "preferred_skills": extract_preferred_skills(text),

        "responsibilities": extract_responsibilities(text),

        "qualifications": extract_qualifications(text)
    }

    return jd_data


if __name__ == "__main__":

    # Step 1: Get JD file
    file_path = get_jd_path()

    # Step 2: Extract original text
    raw_text = extract_jd_text(file_path)

    # Step 3: Preprocess JD
    preprocessing_result = preprocess_jd(raw_text)

    # Step 4: Generate structured JSON
    result = create_jd_output(raw_text)

    # Step 5: Display output
    print("\n========== JOB DESCRIPTION ANALYSIS ==========\n")

    print(json.dumps(result, indent=4, ensure_ascii=False))
