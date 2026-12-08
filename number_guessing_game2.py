#this is same as number_guessing_game just using try and exception in here
#workflow=> 
#generate a random number 
#ask the user to guess it
#if not a valid number then print an error and ask user to enter a valid number
#If number is > guess print too high
#If number is < guess print too low
#else print you won!

import random

secret_number = random.randint(1, 100)
while True:
    try:
        user_guess = int(input("Gusess the number between 1 to 100: "))
        if user_guess<secret_number:
            print("Number is too low!, Guess again")
        elif user_guess>secret_number:
            print("Number is too high!, Guess again")
        else:
            print("Congratulations you guessed it correctly")
            break
            
    except ValueError:
        print("Please enter a valid number") #using try&exception we are displaying user friendly error message to the user