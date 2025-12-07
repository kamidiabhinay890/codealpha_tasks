import random

# Hangman stages
HANGMAN_STAGES = [
    """
       ------
       |    |
       |
       |
       |
       |
    --------
    """,
    """
       ------
       |    |
       |    O
       |
       |
       |
    --------
    """,
    """
       ------
       |    |
       |    O
       |    |
       |
       |
    --------
    """,
    """
       ------
       |    |
       |    O
       |   /|
       |
       |
    --------
    """,
    """
       ------
       |    |
       |    O
       |   /|\\
       |
       |
    --------
    """,
    """
       ------
       |    |
       |    O
       |   /|\\
       |   /
       |
    --------
    """,
    """
       ------
       |    |
       |    O
       |   /|\\
       |   / \\
       |
    --------
    """
]

def display_hangman(wrong_guesses):
    """Display the hangman based on wrong guesses"""
    print(HANGMAN_STAGES[wrong_guesses])

def display_word(word, guessed_letters):
    """Display the word with guessed letters revealed"""
    display = ""
    for letter in word:
        if letter in guessed_letters:
            display += letter + " "
        else:
            display += "_ "
    return display.strip()

def play_hangman():
    """Main game function"""
    # Word list
    words = ["python", "hangman", "computer", "programming", "developer"]
    
    # Select random word
    word = random.choice(words).lower()
    
    # Game variables
    guessed_letters = []
    wrong_guesses = 0
    max_wrong = 6
    
    print("=" * 40)
    print("    WELCOME TO HANGMAN GAME!")
    print("=" * 40)
    print("\nTry to guess the word one letter at a time.")
    print(f"You have {max_wrong} wrong guesses allowed.\n")
    
    # Game loop
    while wrong_guesses < max_wrong:
        # Display current state
        display_hangman(wrong_guesses)
        print(f"\nWord: {display_word(word, guessed_letters)}")
        print(f"Guessed letters: {', '.join(sorted(guessed_letters)) if guessed_letters else 'None'}")
        print(f"Wrong guesses remaining: {max_wrong - wrong_guesses}")
        
        # Check if player won
        if all(letter in guessed_letters for letter in word):
            print("\n" + "=" * 40)
            print(f"🎉 CONGRATULATIONS! You won!")
            print(f"The word was: {word.upper()}")
            print("=" * 40)
            return
        
        # Get player input
        guess = input("\nEnter a letter: ").lower()
        
        # Validate input
        if len(guess) != 1:
            print("❌ Please enter only ONE letter.")
            continue
        
        if not guess.isalpha():
            print("❌ Please enter a valid letter.")
            continue
        
        if guess in guessed_letters:
            print("❌ You already guessed that letter. Try again.")
            continue
        
        # Add guess to list
        guessed_letters.append(guess)
        
        # Check if guess is correct
        if guess in word:
            print(f"✅ Good guess! '{guess.upper()}' is in the word.")
        else:
            wrong_guesses += 1
            print(f"❌ Sorry, '{guess.upper()}' is not in the word.")
    
    # Game over - player lost
    display_hangman(wrong_guesses)
    print("\n" + "=" * 40)
    print("💀 GAME OVER! You ran out of guesses.")
    print(f"The word was: {word.upper()}")
    print("=" * 40)

def main():
    """Main function to run the game"""
    while True:
        play_hangman()
        
        # Ask to play again
        play_again = input("\nDo you want to play again? (yes/no): ").lower()
        if play_again not in ['yes', 'y']:
            print("\nThanks for playing! Goodbye! 👋")
            break
        print("\n" * 2)

if __name__ == "__main__":
    main()