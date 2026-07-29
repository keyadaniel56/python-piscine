class CheckPrime:
    def __init__(self,digit):
        self.digit=digit

    def is_prime(self)->bool:
        if self.digit<2:
            return False

        for i in range(2, self.digit):
            if self.digit%i==0:
                return False
        return True

    def display(self):
        print(self.is_prime())


def main():
    num1=CheckPrime(7)
    num1.display()
    num2=CheckPrime(10)
    num2.display()
    num3=CheckPrime(2)
    num3.display()
    num4=CheckPrime(1)
    num4.display()

if __name__ == "__main__":
    main()