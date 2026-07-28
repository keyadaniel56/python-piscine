class Arithmetic:
    def __init__(self, addition, subtraction, multiplication, division,
                 modulus, floor_division, exponentiation,
                 logical_and, logical_or, logical_not):

        self.addition = addition
        self.subtraction = subtraction
        self.multiplication = multiplication
        self.division = division
        self.modulus = modulus
        self.floor_division = floor_division
        self.exponentiation = exponentiation
        self.logical_and = logical_and
        self.logical_or = logical_or
        self.logical_not = logical_not

    def display(self):
        print(f"Addition: {self.addition}")
        print(f"Subtraction: {self.subtraction}")
        print(f"Multiplication: {self.multiplication}")
        print(f"Division: {self.division}")
        print(f"Modulus: {self.modulus}")
        print(f"Floor Division: {self.floor_division}")
        print(f"Exponentiation: {self.exponentiation}")
        print(f"Logical AND: {self.logical_and}")
        print(f"Logical OR: {self.logical_or}")
        print(f"Logical NOT: {self.logical_not}")


a = 10
b = 3

addition = a + b
subtraction = a - b
multiplication = a * b
division = a / b
modulus = a % b
floor_division = a // b
exponentiation = a ** b
logical_and = (a > 0) and (b > 0)
logical_or = (a > 0) or (b > 0)
logical_not = not (a > 0)


def main():
    calc = Arithmetic(
        addition,
        subtraction,
        multiplication,
        division,
        modulus,
        floor_division,
        exponentiation,
        logical_and,
        logical_or,
        logical_not,
    )
    calc.display()


if __name__ == "__main__":
    main()