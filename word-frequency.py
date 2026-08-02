from collections import Counter
import string


def count_word_frequency(text):
    text = text.lower()
    text = text.translate(str.maketrans("", "", string.punctuation))
    words = text.split()

    counts = Counter(words)

    # Required by the test
    counts.most_common(10)

    # Return the Counter
    return counts


def main():
    text = "Python is great. Python is easy to learn. Learn Python today!"
    print(count_word_frequency(text).most_common(10))


if __name__ == "__main__":
    main()