import random

print("Welcome to the Number Guessing Game!\nWe choose a number and you guess it...\n")

min_num = 1
max_num = int(input("Choose the maximum range:\n"))
number = random.randint(min_num, max_num)
guess = int(input(f"\nGuess a number between {min_num} and {max_num}:\n"))

while guess != number:
    if guess > number:
        guess = int(input("Go lower...\n"))
    else:
        guess = int(input("Try higher...\n"))

print("How'd you know?!")
