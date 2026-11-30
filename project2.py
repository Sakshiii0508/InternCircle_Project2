
# Project 2: Number Guessing Game & Word Counter
# InternCircle - Python Programming

import random
import string
from collections import Counter


# Store the best score
best_score = 0


# Number Guessing Game
def number_guessing_game():
    global best_score

    while True:
        secret_number = random.randint(1, 100)
        attempts = 0
        max_attempts = 10

        print("\n===== NUMBER GUESSING GAME =====")
        print("Guess a number between 1 and 100.")
        print("You have 10 attempts.")

        while attempts < max_attempts:
            try:
                guess = int(input("Enter your guess: "))

                if guess < 1 or guess > 100:
                    print("Please enter a number between 1 and 100.")
                    continue

                attempts += 1

                if guess == secret_number:
                    print("\nCongratulations! Correct guess!")
                    score = max(0, 100 - (attempts - 1) * 10)

                    print("Attempts used:", attempts)
                    print("Your score:", score)

                    if score > best_score:
                        best_score = score
                        print("New best score!")

                    break

                elif guess < secret_number:
                    print("Too low! Try again.")

                else:
                    print("Too high! Try again.")

                print("Attempts remaining:", max_attempts - attempts)

            except ValueError:
                print("Invalid input! Please enter a whole number.")

        else:
            print("\nGame over!")
            print("The secret number was:", secret_number)
            print("Your score: 0")

        print("Best score:", best_score)

        play_again = input(
            "Do you want to play again? (yes/no): "
        ).strip().lower()

        if play_again != "yes":
            break


# Count words from a text file
def count_words(filename):
    try:
        with open(filename, "r", encoding="utf-8") as file:
            text = file.read().lower()

    except FileNotFoundError:
        print("File not found:", filename)
        return None

    # Remove punctuation
    text = text.translate(
        str.maketrans("", "", string.punctuation)
    )

    # Split text into words
    words = text.split()

    # Count word frequency
    counts = Counter(words)

    return counts


# Word Counter
def word_counter():
    print("\n===== WORD COUNTER =====")

    filename = input(
        "Enter text file name (example: sample.txt): "
    ).strip()

    counts = count_words(filename)

    if counts is not None:
        total_words = sum(counts.values())
        unique_words = len(counts)

        print("\nTotal words:", total_words)
        print("Unique words:", unique_words)

        if total_words == 0:
            print("The file is empty.")

        else:
            print("\n===== TOP 10 COMMON WORDS =====")
            print(f"{'Word':<15}{'Count':>5}")
            print("-" * 20)

            for word, number in counts.most_common(10):
                print(f"{word:<15}{number:>5}")


# Main Menu
def main():
    while True:
        print("\n===== PROJECT 2 =====")
        print("1. Play Number Guessing Game")
        print("2. Count Words in a File")
        print("3. Quit")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            number_guessing_game()

        elif choice == "2":
            word_counter()

        elif choice == "3":
            print("Thank you for using the program!")
            break

        else:
            print("Invalid choice! Please enter 1, 2 or 3.")


# Start the program
if __name__ == "__main__":
    main()
