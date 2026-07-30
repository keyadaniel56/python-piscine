def main():
    even_squares = [n ** 2 for n in range(1, 101) if n % 2 == 0]
    print(even_squares)

main()