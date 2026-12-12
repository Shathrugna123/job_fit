from pathlib import Path
resume = input("Enter the path to the directory containing PDF files: ")
def get_pdf_files(resume):
    file = Path(resume)

    if not file.exists():
        print("The specified path does not exist.")
        return []
    else:
        pdf_files = [f for f in file.iterdir() if f.suffix.lower() == '.pdf']
        return pdf_files