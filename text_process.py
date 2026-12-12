from pdf import get_pdf_files

def clean(pdf_files):
    text = pdf_files.strip()
    lines = text.splitlines()

    cleaned_lines = [line.strip() for line in lines if line.strip()]
    cleaned_text = '\n'.join(cleaned_lines)
    return cleaned_text