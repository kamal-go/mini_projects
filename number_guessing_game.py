import random

user_guess = int(input("Guess a number between 1 and 100: "))
secret_number = random.randint(1, 100)

while True:
    if user_guess < secret_number:
        print("Too Low!, Try again.")
        user_guess = int(input("Guess the number "))
    elif user_guess> secret_number:
        print("Too High!, Try again.")
        user_guess = int(input("Guess the number "))
    else:
        print("Congratulations! You guessed the correct number!")
        break