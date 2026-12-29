from random import randint

computer = randint(1,100)
guesses = 1
n = -1
while (n != computer):
    n = int(input("Guess the number:"))
    if (n > computer):
        print("Go lower")
        guesses+=1
    elif(n<computer):
        print("Go higher")
        guesses+=1
    else:
        print("Correct")

print(f"You have guessed the {computer} correctly in {guesses} attempts.")
