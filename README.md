# heads-or-tails

Description

A simple Python coin toss game where the player competes against the computer. The computer randomly selects Heads or Tails using one of two random methods.

How to Play

1. Run the Python program.
2. Choose one of the two random methods:
   - Option 1: "random.randint()"
   - Option 2: "random.random()"
3. Enter your choice: "Head" or "Tails".
4. The computer randomly selects a side.
5. The program compares both choices and displays the result.

Random Methods Used

- random.randint(0, 1): Generates a random integer between 0 and 1.
- random.random(): Generates a random floating-point number between 0 and 1. The program uses this number to determine the coin side.

Concepts Used

- Python variables
- User input and output
- Type conversion using "int()"
- Conditional statements ("if", "elif", "else")
- Comparison operators
- String methods ("lower()")
- F-strings
- Random number generation using the "random" module

How to Run

Make sure Python is installed, then run:

python main.py

Future Improvements

- Add input validation for the player's choice.
- Allow the player to play multiple rounds.
- Display the score after each round.
