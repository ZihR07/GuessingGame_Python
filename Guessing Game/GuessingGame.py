import random

def guessing_game():
    # Generate a random number between 1 and 100
    number = random.randint(1, 100)
    print("Welcome to the Guessing Game!")
    print("I have selected a number between 1 and 100.")
    
    while True:
        # Get user input and ensure it's a number
        try:
            guess = int(input("Enter your guess: "))
        except ValueError:
            print("Please enter a valid number!")
            continue

        # Check if guess is within range
        if guess < 1 or guess > 100:
            print("Please guess a number between 1 and 100.")
            continue

        # Compare the guess to the generated number
        if guess == number:
            print("You are right, great job!")
            break
        elif guess < number:
            print("Your guess is low, try again!")
        else:
            print("Your guess is high, try again!")

# Run the game
guessing_game()
