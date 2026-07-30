import math

def min_max_avg(numbers):
    return min(numbers), max(numbers), sum(numbers) / len(numbers)

def circle_properties(r):
    return math.pi * r ** 2, 2 * math.pi * r

def sum_and_product(numbers):
    product = 1
    for number in numbers:
        product *= number
    return sum(numbers), product

def main():
    print(min_max_avg([1, 5, 9, 3, 7]))
    print(circle_properties(5))
    print(sum_and_product([1, 2, 3, 4, 5]))

if __name__ == "__main__":
    main()