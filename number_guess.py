import random

MAX_ATTEMPTS = 10

def print_instructions():
    print("=" * 50)
    print(" 🎮 Welcome to the Number Guessing Game! 🎮 ")
    print("=" * 50)
    print("I am thinking of a number between 1 and 100.")
    print("Your job is to guess it in as few tries as possible.")
    print(f"You have a maximum of {MAX_ATTEMPTS} attempts per round.")
    print("After each guess, I will tell you if it’s too high or too low.")
    print("Type 'q' anytime to quit the round.")
    print("=" * 50)

def get_guess():
    while True:
        user_input = input("Enter your guess (1-100) or 'q' to quit: ").strip().lower()
        if user_input == "q":
            return None
        try:
            guess = int(user_input)
            if 1 <= guess <= 100:
                return guess
            else:
                print("⚠️ Please enter a number between 1 and 100.")
        except ValueError:
            print("⚠️ Invalid input. Enter a number or 'q' to quit.")

def play_round():
    secret_number = random.randint(1, 100)
    attempts = 0
    print(f"\nI'm thinking of a number between 1 and 100. You have {MAX_ATTEMPTS} tries!")

    while attempts < MAX_ATTEMPTS:
        guess = get_guess()
        if guess is None:
            print(f"You gave up! The number was {secret_number}.")
            return False
        attempts += 1
        if guess < secret_number:
            print("Too low! Try again.")
        elif guess > secret_number:
            print("Too high! Try again.")
        else:
            print(f"🎉 Correct! You guessed it in {attempts} tries.")
            return True
        print(f"Attempts left: {MAX_ATTEMPTS - attempts}")

    print(f"❌ Out of attempts! The number was {secret_number}.")
    return False

def main():
    print_instructions()
    wins = 0
    losses = 0

    while True:
        print("\nMenu:")
        print("1. Play a new round")
        print("2. View score")
        print("3. Quit")

        choice = input("Choose an option (1/2/3): ").strip()
        if choice == "1":
            result = play_round()
            if result:
                wins += 1
            else:
                losses += 1
        elif choice == "2":
            print(f"\n📊 Your Score: {wins} Wins, {losses} Losses")
        elif choice == "3":
            print("\nThanks for playing! Goodbye 👋")
            break
        else:
            print("⚠️ Invalid choice. Please pick 1, 2, or 3.")

if __name__ == "__main__":
    main()
