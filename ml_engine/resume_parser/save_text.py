
def save_text(text, output_path):

    with open(output_path, "w", encoding="utf-8") as file:
        file.write(text)

    print("Text saved successfully!")
