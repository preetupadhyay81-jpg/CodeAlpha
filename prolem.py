import random

# List of predefined words
words = ["apple", "banana", "orange", "grapes", "mango"]

# Randomly choose a word
secret_word = random.choice(words)

# Create blanks for the word
guessed_word = ["_"] * len(secret_word)

# Store guessed letters
guessed_letters = []

# Maximum incorrect guesses
attempts_left = 6

print("Welcome to Hangman!")
print("Guess the word letter by letter.")

# Game loop
while attempts_left > 0 and "_" in guessed_word:

    print("\nWord:", " ".join(guessed_word))
    print("Incorrect guesses left:", attempts_left)

    guess = input("Enter a letter: ").lower()

    # Check if already guessed
    if guess in guessed_letters:
        print("You already guessed that letter.")
        continue

    guessed_letters.append(guess)

    # Check if letter is in the word
    if guess in secret_word:
        print("Correct!")

        # Reveal all matching letters
        for i in range(len(secret_word)):
            if secret_word[i] == guess:
                guessed_word[i] = guess
    else:
        print("Wrong guess!")
        attempts_left -= 1

# Game result
if "_" not in guessed_word:
    print("\nCongratulations!\n You guessed the word:", secret_word)
else:
    print("\nGame Over!")
    print("The word was:", secret_word)