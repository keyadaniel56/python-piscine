from collections import Counter
import string


def word_frequency(text):
    text=text.lower()

    text=text.translate(str.maketrans("","", string.punctuation))

    words=text.split()

    counts=Counter(words)

    return counts.most_common(10)

# Example usage


def main():
    # Example usage
   text = "Python is great. Python is easy to learn. Learn Python today!"
   print(word_frequency(text))


if __name__ == "__main__":
    main()
