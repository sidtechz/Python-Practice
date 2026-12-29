#Rock, Paper and Scissor
import random

computer = random.choice([0,1,-1])
user = input("Enter your choice(Rock/Paper/Scissor):")
userdict = {"Rock": 0, "Paper":1, "Scissor": -1}
compdict = { 0:"Rock", 1: "Paper", -1:"Scissor"}
you = userdict[user]

print(f"You chose {user}\nComputer chose {compdict[computer]}")
if ((computer == you)):
    print("Its Draw!")
else:

    if ((computer - you) == -2 or (computer - you) == 1):
        print("You lost!")
    else:
        print("You win!")
