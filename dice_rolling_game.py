import random


while True:
    roll = input("Enter you want to roll the dice (y/n): ").lower()
    if roll == 'y':
        dice = random.randint(1, 6)
        print(f"You rolled a {dice}!")
    elif roll == 'n':
        print("Thanks for playing!")
        break
    else:
        print("Invalid input. Please enter 'y' to roll the dice or 'n' to quit.")
        