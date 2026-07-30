import re

def main():
    odd_numbers=[i for i in range(1,51) if i%2!=0]
    print(odd_numbers)
    power_tuples=[(x, x**2, x**3) for x in range(1,11)]
    print(power_tuples)

    test_sentence="These apple  orange fruits are completely awesome!"
    vowels="aeiou"

    vowel_words=[
        word.strip(".,!?")
        for word in test_sentence.split()
        if word.strip(".,!?").lower().startswith(tuple(vowels))
    ]

    print(vowel_words)

if __name__=="__main__":
    main()
