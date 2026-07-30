from functools import reduce

def main():
    # Convert Celsius to Fahrenheit
    celsius = [0, 20, 30, 100]
    fahrenheit = list(map(lambda c: (c * 9 / 5) + 32, celsius))
    print(fahrenheit)

    # Extract even numbers
    numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    even_numbers = list(filter(lambda x: x % 2 == 0, numbers))
    print(even_numbers)

    # Calculate product of all elements
    values = [1, 2, 3, 4, 5]
    product = reduce(lambda x, y: x * y, values)
    print(product)

if __name__ == "__main__":
    main()