import random
computer = random.choice(["rock" , "paper" , "scissors"])
user = input("Enter rock, paper or scissors: ")
user = user.lower()
print("You chose" , user)
print("The computer chose" , computer)
if computer == user:
    print("It is a tie")
elif (computer == "rock" and user == "paper") or (computer == "paper" and user == "scissors") or (computer == "scissors" and user == "rock"):
    print("You win the game")
else:
    print("You lose the game")