# number guessing game
import random

lowest_num = 1
highest_num = 100
answer = random.randint(lowest_num, highest_num)
guess = 0
is_running = True

print("Welcome to the Number Guessing Game!")
print(f"I'm thinking of a number between {lowest_num} and {highest_num}.")
print("Try to guess the number!")

while is_running:
    guesses = input(f"Enter your guess ({lowest_num}-{highest_num}): ")
    if guesses.isdigit():
        guesses = int(guesses)
        guesses += 1
        if guesses < lowest_num or guess > highest_num:
            print(f"Please guesses a number within the range of {lowest_num} to {highest_num}.")
        elif guesses < answer:
            print("Too low! Try again.")
        elif guesses > answer:
            print("Too high! Try again.")
        else:
            print(f"Congratulations! You've guessed the number {answer} correctly!")
            is_running = False
    else:
        print("Please enter a valid number.")
        print(f"Hint: The number is between {lowest_num} and {highest_num}.")
guesses = 0
print(f"You made {guesses} guesses.")
guesses = 0
print("Thanks for playing!")


