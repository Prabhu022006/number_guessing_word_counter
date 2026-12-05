
import random
from collections import Counter

# --------------------------------
# PART 1: NUMBER GUESSING GAME
# --------------------------------

def number_guessing_game():

    print("\n===== NUMBER GUESSING GAME =====")
    print("Guess a number between 1 and 100!")

    secret_number = random.randint(1, 100)
    attempts = 0
    score = 100

    while True:
        try:
            guess = int(input("Enter your guess: "))

            if guess < 1 or guess > 100:
                print("Please enter a number between 1 and 100.")
                continue

            attempts += 1

            if guess < secret_number:
                print("Too low! Try again.")

            elif guess > secret_number:
                print("Too high! Try again.")

            else:
                print("\nCongratulations! You guessed correctly!")
                print("Secret number:", secret_number)
                print("Total attempts:", attempts)

                score = max(0, 100 - (attempts - 1) * 10)
                print("Your score:", score)
                break

        except ValueError:
            print("Invalid input! Please enter a whole number.")


# --------------------------------
# PART 2: WORD COUNTER
# --------------------------------

def word_counter():

    print("\n===== WORD COUNTER =====")

    filename = input("Enter text file name (example: sample.txt): ")

    try:
        with open(filename, "r", encoding="utf-8") as file:
            text = file.read()

        words = text.split()
        total_words = len(words)

        cleaned_words = [
            word.strip(".,!?;:\"'()[]{}").lower()
            for word in words
        ]

        cleaned_words = [word for word in cleaned_words if word]

        frequency = Counter(cleaned_words)

        print("\nTotal words:", total_words)
        print("Unique words:", len(frequency))

        print("\nWord Frequency:")

        for word, count in frequency.most_common():
            print(word, ":", count)

    except FileNotFoundError:
        print("Error: File not found. Please check the file name.")

    except PermissionError:
        print("Error: You do not have permission to read this file.")


# --------------------------------
# MAIN MENU
# --------------------------------

def main():

    while True:

        print("\n================================")
        print(" NUMBER GUESSING & WORD COUNTER")
        print("================================")

        print("1. Number Guessing Game")
        print("2. Word Counter")
        print("3. Exit")

        choice = input("\nEnter your choice (1-3): ").strip()

        if choice == "1":
            number_guessing_game()

        elif choice == "2":
            word_counter()

        elif choice == "3":
            print("Thank you for using the program!")
            break

        else:
            print("Invalid choice! Please select 1, 2 or 3.")


# Start the program
if __name__ == "__main__":
    main()
