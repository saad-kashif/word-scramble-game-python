import random

# List of words for the game
words = ["python", "saad", "mohsnim", "computer", "science", "keyboard", "mouse", "screen"]

def scramble_word(word):
    """Scramble the letters of the word"""
    word_letters = list(word)
    random.shuffle(word_letters)
    return ''.join(word_letters)

def play_game():
    # Choose a random word
    original_word = random.choice(words)
    scrambled_word = scramble_word(original_word)

    print("Welcome to the Word Scramble Game! ")
    print("Guess the original word from the scrambled letters.")

    # Provide hints
    print(f"Hint: The word has {len(original_word)} letters.")
    print(f"First letter: {original_word[0]}")
    print(f"Last letter: {original_word[-1]}")

    print(f"Scrambled word: {scrambled_word}")

    while True:
        guess = input("Your guess: ")

        if guess.lower() == original_word:
            print("Congratulations! You guessed the correct word!")
            break
        else:
            print("Incorrect guess. Try again!")

# Start the game
play_game()
