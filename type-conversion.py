class TypeCOnversion:
    def __init__(self, x,y,z):
        self.x=x
        self.y=y
        self.z=z
    
    def int_to_string(self):
        return str(self.x)
    
    def float_to_int(self):
        return int(self.y)
    
    def to_bool(self):
        return bool(self.z)

    def display(self):
        print(f"{self.int_to_string()} is now a string!")
        print(self.float_to_int())
        print(self.to_bool())
    
    
x=42
y=3.14
z=False

def main():
    converter=TypeCOnversion(x,y,z)
    converter.display()


if __name__ == "__main__":
    main()