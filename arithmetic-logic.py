class Arithmetic:
    def __init__(self, a, b):
        self.a = a
        self.b = b

    def addition(self):
        return self.a + self.b

    def subtraction(self):
        return self.a - self.b

    def multiplication(self):
        return self.a * self.b

    def division(self):
        return self.a / self.b

    def modulus(self):
        return self.a % self.b

    def floor_division(self):
        return self.a // self.b

    def exponentiation(self):
        return self.a ** self.b

    def logical_and(self):
        return (self.a > 0) and (self.b > 0)

    def logical_or(self):
        return (self.a > 0) or (self.b > 0)

    def logical_not(self):
        return not (self.a > 0)

    def display(self):
        print(f"Addition: {self.addition()}")
        print(f"Subtraction: {self.subtraction()}")
        print(f"Multiplication: {self.multiplication()}")
        print(f"Division: {self.division()}")
        print(f"Modulus: {self.modulus()}")
        print(f"Floor Division: {self.floor_division()}")
        print(f"Exponentiation: {self.exponentiation()}")
        print(f"Logical AND: {self.logical_and()}")
        print(f"Logical OR: {self.logical_or()}")
        print(f"Logical NOT: {self.logical_not()}")


# Required variables
a = 10
b = 3


def main():
    calc = Arithmetic(a, b)
    calc.display()


if __name__ == "__main__":
    main()