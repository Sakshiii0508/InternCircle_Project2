# Number Guessing Game & Word Counter

## Project Overview
This project is developed using Python. It combines a Number Guessing Game and a Word Counter in one menu-driven program.

## Features

### 1. Number Guessing Game
- Generates a random number between 1 and 100.
- Allows the player 10 attempts to guess the number.
- Displays hints such as Too High and Too Low.
- Calculates the score based on the number of attempts.
- Provides an option to play again.
- Maintains the best score during the program session.

### 2. Word Counter
- Reads text from a file named `sample.txt`.
- Counts the total number of words.
- Counts the number of unique words.
- Displays the top 10 most frequently used words.
- Ignores uppercase and lowercase differences and punctuation.
- Handles missing files with a helpful error message.

## Scoring Rule
The player starts with 100 points. 10 points are deducted for each incorrect guess. The maximum score is 100, and the minimum score is 10 for a correct guess on the tenth attempt. If the player fails to guess the number within 10 attempts, the score is 0.

## Technologies Used
- Python
- Random module
- Collections Counter
- String module
- Python IDLE

## Files Included
- `project2.py` – Main Python program.
- `sample.txt` – Sample text file used for word counting.

## Conclusion
This project demonstrates the use of Python functions, loops, conditional statements, random number generation, file handling, exception handling and word frequency analysis.
