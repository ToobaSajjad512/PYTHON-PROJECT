import random

secret = random.randint(1, 20)
attempts = 3

print("Welcome to Number Guessing Game!")
print("Guess a number between 1 and 20.")

for i in range(attempts):
    guess = int(input("Enter your guess: "))

    if guess == secret:
        print("Congratulations! You won!")
        break
    elif guess < secret:
        print("Try a higher number!")
    else:
        print("Try a lower number!")

    print("Attempts left:", attempts - i - 1)

else:
    print("Game Over!")
    print("The correct number was:", secret)