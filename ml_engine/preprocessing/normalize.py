
def normalize(text):
    text = text.lower()

    text = text.strip()

    lines = text.splitlines()

    clean_lines = []

    for line in lines:

        clean_line = " ".join(line.split())

        if clean_line:
            clean_lines.append(clean_line)

    return "\n".join(clean_lines)
