
# 📘 Assignment: Hangman Game

## 🎯 Objective

Build a classic word-guessing game using Python strings, loops, user input, and conditional statements.

## 📝 Tasks

### 🛠️ Set Up the Hangman Game

#### Description
Create the initial data and display for a Hangman game that selects a word and tracks the player's progress.

#### Requirements
Completed program should:

- Store at least five words in a list.
- Randomly select one word from the list.
- Keep track of letters that the player has guessed.
- Display the hidden word using underscores for unguessed letters, such as `_ _ _ _`.
- Set the number of incorrect guesses allowed to six.

### 🛠️ Process Player Guesses

#### Description
Write the game loop that prompts the player to enter letters and updates the game state after each guess.

#### Requirements
Completed program should:

- Ask the player to guess one letter.
- Check whether the guess is present in the hidden word.
- Reveal all matching letters in the displayed word.
- Decrease the remaining attempts when the guess is incorrect.
- Ignore or reject input that is not exactly one alphabetic letter.
- Display the guessed letters and remaining attempts after each turn.

### 🛠️ End the Game

#### Description
Finish the program by detecting when the player wins or loses and displaying a clear result.

#### Requirements
Completed program should:

- End the game when every letter in the hidden word has been guessed.
- End the game when the player has no incorrect attempts remaining.
- Display a win message and the completed word when the player wins.
- Display a lose message and reveal the hidden word when the player loses.
