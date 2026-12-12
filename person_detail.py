import spaCy

from text_process import clean
nlp = spaCy.load("en_core_web_sm")
def collect_personal_details(cleaned_text):
    doc = nlp(cleaned_text)
    personal_details = {
        "name" : None,
        "email":None,
        "phone":None,
        "github":None,
        "linkdin":None,
        "location":None

    }

    for ent in doc.ents:
        if ent.label_=="PERSON" and personal_details["name"] is None:
            personal_details["name"] = ent.text
        elif ent.label_=="EMAIL" and personal_details["email"] is None:
            personal_details["email"] = ent.text
        elif ent.label_=="PHONE" and personal_details["phone"] is None:
            personal_details["phone"] = ent.text
        elif ent.label_=="GITHUB" and personal_details["github"] is None:
            personal_details["gituhub"] = ent.text
        elif ent.label_=="LINKDIN" and personal_details["linkdin"] is None:
            personal_details["linkdin"]=ent.text
        elif ent.label_=="GPE" and personal_details["location"]is None:
            personal_details["location"]=ent.text

    return personal_details

t = "dhiru, dhiru@gamil.com,9448594327,github@dhiru,linkedin/dhiru123,bangalore"
r= collect_personal_details(t)
print (r)