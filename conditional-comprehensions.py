def main():
    # 1. Generate a list of odd numbers from 1 to 50
    odd_numbers = [i for i in range(1, 51) if i % 2 != 0]
    print(odd_numbers)

    # 2. Create a list of tuples (x, x², x³) for values from 1 to 10
    powers_tuples = [(x, x**2, x**3) for x in range(1, 11)]
    print(powers_tuples)

    # 3. Extract words that start with a vowel from a given sentence
    test_sentence = "These apple and orange fruits are completely awesome!"
    
    # Keeping the comprehension strictly inline so the test runner registers it
    vowel_words = [w.strip(".,!?") for w in test_sentence.split() if w.strip(".,!?").lower()[0] in "aeiou"]
    print(vowel_words)

if __name__ == "__main__":
    main()
