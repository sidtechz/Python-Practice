from random import randint
class train:
    trainNo = int(input("Enter your Train No.:"))
    fro = input("From:")
    too = input("to:")
    def book(self):
        print(f"Ticket is booked for Train No.{self.trainNo} from {self.fro} to {self.too}.",end =" ")
    def getstatus(self):
        print(f"Train No.{self.trainNo} from {self.fro} to {self.too} is running on time.",end =" ")
    def fair(self):
        print(f"The ticket fair for Train No.{self.trainNo} from {self.fro} to {self.too} is {randint(222,5555)}",end =" ")

trainstatus = train()
print(trainstatus.book())
print(trainstatus.getstatus())
print(trainstatus.fair())

    
    
