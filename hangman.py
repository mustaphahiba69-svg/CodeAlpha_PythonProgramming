import random

words = ["apple", "chair", "football", "table", "house"]
word = random.choice(words)

guessed = []
mistakes = 0

print("Welcome to Hangman!")

while mistakes < 6:
    display = ""

    for letter in word:
        if letter in guessed:
            display += letter
        else:
            display += "_"

    print("Word:", display)
    print("Remaining guesses:", 6 - mistakes)

    if display == word:
        print("You win!")
        break

    guess = input("Guess a letter: ").lower().strip()

    if len(guess) != 1 or not guess.isalpha():
        print("Please enter one letter.")
    elif guess in guessed:
        print("You already guessed that letter.")
    else:
        guessed.append(guess)

        if guess not in word:
            mistakes += 1
            print("Wrong letter!")

else:
    print("Game over! The word was", word)