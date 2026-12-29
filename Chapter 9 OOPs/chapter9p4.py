class calculator:
    number = int(input("Enter:"))
    def __init__(self):
        print(f"The number is: {self.number}")
    def sq(self):
        print(f"The square is:{self.number*self.number}")
    def cube(self):
        print(f"The cube is:{self.number*self.number*self.number}")
    def sqr(self):
        print(f"The squareroot is:{self.number**1/2}")

    @staticmethod
    def greet():
        print("Thank you!")





calc = calculator()
calcu = input("What you want to calculate (square/cube/squareroot):")

if calcu.lower() == "square":
    calc.sq()
elif calcu.lower() == "cube":
    calc.cube()
elif calcu.lower() == "squareroot":
    calc.sqr()
else:
    print("Invalid choice")

calc.greet()