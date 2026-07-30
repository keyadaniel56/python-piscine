from functools import reduce

def main():
    celsius = [0, 20, 30, 100]
    fahrenheit = list(map(lambda c: (c * 9 / 5) + 32, celsius))
    print(fahrenheit)

    numbers = [1, 2, 3, 4, 5]
    even_numbers = list(filter(lambda x: x % 2 == 0, numbers))
    print(even_numbers)

    product = reduce(lambda x, y: x * y, numbers)
    print(product)

if __name__ == "__main__":
    main()