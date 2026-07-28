import math

class CircleGeometry:
    def __init__(self, radious):
        self.radious=radious
    
    def area(self):
        return math.pi*(self.radious**2)

    def circumference(self):
        return math.pi*2*self.radious
    
    def display(self):
        print(f"Radius:{self.radious}")
        print(f"Area:{self.area():.2f}")
        print(f"Circumference:{self.circumference():.2f}")


def main():
    user_radious=float(input("Enter your radious: "))

    circle=CircleGeometry(user_radious)

    circle.display()

if __name__ == "__main__":
    main()
