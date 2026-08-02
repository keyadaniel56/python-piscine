from collections import Counter
import string


def count_word_frequency(text):
    text = text.lower()
    text = text.translate(str.maketrans("", "", string.punctuation))
    words = text.split()

    return Counter(words)


def main():
    text = "Python is great. Python is easy to learn. Learn Python today!"
    print(count_word_frequency(text))


if __name__ == "__main__":
    main()