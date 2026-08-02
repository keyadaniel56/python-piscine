import re


def extract_emails(text):
    pattern = r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b"
    return re.findall(pattern, text)


def extract_dates(text):
    pattern = r"\b\d{4}-\d{2}-\d{2}\b"
    return re.findall(pattern, text)


def replace_word(text, old_word, new_word):
    pattern = rf"\b{re.escape(old_word)}\b"
    return re.sub(pattern, new_word, text)


def main():
    text = (
        "Contact support@example.com or sales@example.org. "
        "Meeting on 2023-07-15 and 2024-01-20."
    )

    print(extract_emails(text))
    print(extract_dates(text))
    print(replace_word("Java is awesome. Java is powerful.", "Java", "Python"))


if __name__ == "__main__":
    main()