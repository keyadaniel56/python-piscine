def main():
    return [n ** 2 for n in range(1, 101) if n % 2 == 0]


if __name__ == "__main__":
    print(main())