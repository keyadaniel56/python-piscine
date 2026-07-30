def pascals_triangle(n):
    row = []

    for i in range(n):
        if i == 0:
            row = [1]
        else:
            new_row = [1]
            for j in range(len(row) - 1):
                new_row.append(row[j] + row[j + 1])
            new_row.append(1)
            row = new_row

        spaces = " " * (n - i - 1)
        print(spaces + " ".join(map(str, row)))


def main():
    pascals_triangle(5)


if __name__ == "__main__":
    main()