import random

print("Welcome to the Number Guesser Game!") 
random_number = random.randint(1,100)
attempts=0

while True:
    attempts += 1
    user_guess = input("Please enter your guess (between 1 and 100) :" )
    if not user_guess.isdigit():
        print("Invalid input. Please enter a number between 1 and 100.")
        continue
    user_guess = int(user_guess)
    if user_guess==random_number:
        print("Congratulations! You've guessed the correct number.")
        print("You took", attempts, "attempts to guess the number.")
        break
    elif user_guess < random_number:
        print("Number is too low. Try again.")
    else:
        print("Number is too high. Try again.")

    
    

