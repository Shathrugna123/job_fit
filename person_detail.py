
import spacy

nlp = spacy.load("en_core_web_sm")


def collect_personal_details(cleaned_text):

    doc = nlp(cleaned_text)

    personal_details = {
        "name": None,
        "email": None,
        "phone": None,
        "github": None,
        "linkedin": None,
        "location": None
    }

    # --------------------------------
    # 1. NAME AND LOCATION EXTRACTION
    # --------------------------------

    for ent in doc.ents:

        if ent.label_ == "PERSON" and personal_details["name"] is None:
            # Avoid contact information being selected as a name
            if "@" not in ent.text and not any(char.isdigit() for char in ent.text):
                personal_details["name"] = ent.text

        elif ent.label_ in ["GPE", "LOC"] and personal_details["location"] is None:
            personal_details["location"] = ent.text

    # --------------------------------
    # 2. EMAIL EXTRACTION
    # --------------------------------

    for word in cleaned_text.split():

        word = word.strip(" ,;()<>")

        if "@" in word:

            parts = word.split("@")

            if len(parts) == 2 and "." in parts[1]:
                personal_details["email"] = word
                break

    # --------------------------------
    # 3. PHONE EXTRACTION
    # --------------------------------

    for word in cleaned_text.split():

        digits = "".join(char for char in word if char.isdigit())

        if len(digits) == 10:
            personal_details["phone"] = digits
            break

    # --------------------------------
    # 4. GITHUB EXTRACTION
    # --------------------------------

    for word in cleaned_text.split():

        word = word.strip(" ,;()<>")

        if "github.com/" in word.lower():
            personal_details["github"] = word
            break

    # --------------------------------
    # 5. LINKEDIN EXTRACTION
    # --------------------------------

    for word in cleaned_text.split():

        word = word.strip(" ,;()<>")

        if "linkedin.com/in/" in word.lower():
            personal_details["linkedin"] = word
            break

    return personal_details


# --------------------------------
# TESTING
# --------------------------------

if __name__ == "__main__":

    sample_text = """
    Dhiru

    Email: dhiru@gmail.com
    Phone: 9448594327

    GitHub: https://github.com/dhiru
    LinkedIn: https://linkedin.com/in/dhiru123

    Location: Bangalore, Karnataka, India
    """

    result = collect_personal_details(sample_text)

    print("\nPERSONAL INFORMATION")
    print("--------------------")

    for key, value in result.items():
        print(f"{key}: {value}")
