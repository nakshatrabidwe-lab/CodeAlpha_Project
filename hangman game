import random

def play_hangman():
    # Predefined pool of words
    word_bank = ["python", "software", "dynamic", "handler", "backend"]
    target_word = random.choice(word_bank)
    guessed_letters = set()
    mistakes_remaining = 6

    print("--- Welcome to Hangman! ---")
    print("Try to guess the hidden word letter by letter.")

    while mistakes_remaining > 0:
        # Display current progress (e.g., p y _ h o n)
        current_display = [letter if letter in guessed_letters else "_" for letter in target_word]
        print("\nWord progress: " + " ".join(current_display))
        print(f"Mistakes left: {mistakes_remaining}")
        
        # Check for a win
        if "_" not in current_display:
            print(f"🎉 Congratulations! You guessed the word: {target_word}")
            return

        # Get player input
        user_guess = input("Enter a letter: ").strip().lower()

        # Input validation
        if len(user_guess) != 1 or not user_guess.isalpha():
            print("⚠️ Invalid input. Please enter a single alphabetical letter.")
            continue
        
        if user_guess in guessed_letters:
            print(f"You already tried the letter '{user_guess}'. Attempt a different one.")
            continue

        # Process the guess
        guessed_letters.add(user_guess)

        if user_guess in target_word:
            print(f"Good job! '{user_guess}' is in the word.")
        else:
            print(f"Sorry, '{user_guess}' is not in the word.")
            mistakes_remaining -= 1

    print(f"\nGame Over! 😢 You've run out of attempts. The word was: {target_word}")

if __name__ == "__main__":
    play_hangman()