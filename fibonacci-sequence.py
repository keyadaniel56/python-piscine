class Fibonacci:
    def __init__(self,digit):
        self.digit=digit
    
    def get_sequence(self):
        if self.digit<=0:
            return []
        
        if self.digit==1:
            return [0]
       

        sequence=[0,1]

        while len(sequence)<self.digit:
            next_num=sequence[-1]+sequence[-2]
            sequence.append(next_num)
        return sequence

    def display(self):
        print(f"Fibonacci sequence:{self.get_sequence()}")
       

def main():
    prompt=int(input("Enter number of terms: "))
    fib_obj=Fibonacci(prompt)
    fib_obj.display()

if __name__ == "__main__":
    main()