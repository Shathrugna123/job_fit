
import spacy

nlp = spacy.load("en_core_web_sm")


def extract_candidate_info(text):

    doc = nlp(text)

    candidate_info = {
        "name": None,
        "email": None,
        "location": None
    }

    # Extract name and location using NER
    for ent in doc.ents:

        if ent.label_ == "PERSON" and candidate_info["name"] is None:
            candidate_info["name"] = ent.text

        elif ent.label_ == "GPE" and candidate_info["location"] is None:
            candidate_info["location"] = ent.text

    # Extract email
    for token in doc:

        if token.like_email:
            candidate_info["email"] = token.text
            break

    return candidate_info


# Testing
resume_text = """
Dhiru Kumar
Email: dhiru@gmail.com
Location: Bangalore
Python Developer
"""

result = extract_candidate_info(resume_text)

print(result)
