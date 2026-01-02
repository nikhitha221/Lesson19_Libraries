import random
print("Welcome to guess the number game! Guess a number between 1 and 100.")
computer = random.randint(1, 100)
if computer % 2 == 0:
    print("The hint is the number is an even number")
else:
    print("The hint is the number is odd")
while True:
    user = int(input("Enter your guess: "))
    if computer == user:
        print("You guessed the number")
        break
    elif computer < user:
        print("Your guess is too high. Try a lower number")
    elif computer > user:
        print("Your guess is too low. Try a higher number")