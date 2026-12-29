'''0 = rock
1 = paper
-1 = scissor'''
import random

computer = random.choice([0,1,-1])
user = input("Enter your choice:")
userdict = {"Rock": 0, "Paper":1, "Scissors": -1}
compdict = { 0:"Rock", 1: "Paper", -1:"Scissors"}
you = userdict[user]

print(f"You chose {user}\nComputer chose {compdict[computer]}")

if (computer == you):
    print("Its Draw!")
else:
    if (computer == -1 and you == 1): #-2
        print("You lost!")
    elif (computer == -1 and you == 0): #-1
        print("You win!")
    elif (computer == 1 and you == 0): #1
        print("You lost!")
    elif (computer == 1 and you == -1): #2
        print("You win!")
    elif (computer == 0 and you == 1): #-1
        print("You win!")
    elif (computer == 0 and you == -1): #1
        print("You lost!")
    else:
        ("Something went wrong!")
