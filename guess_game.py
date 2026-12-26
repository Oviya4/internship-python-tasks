import random


def play_guessing_game(low: int = 1, high: int = 100, max_attempts: int = 7) -> None:
    secret = random.randint(low, high)
    attempts = 0

    print(f"\nNumber Guessing Game ({low} to {high}) — Max attempts: {max_attempts}")

    while attempts < max_attempts:
        raw = input(f"Attempt {attempts + 1}/{max_attempts} — Enter your guess: ").strip()
        try:
            guess = int(raw)
        except ValueError:
            print("Please enter a valid integer.")
            continue

        attempts += 1

        if guess < secret:
            print("Too low!")
        elif guess > secret:
            print("Too high!")
        else:
            score = max(10, (max_attempts - attempts + 1) * 20)
            print(f"Correct! You guessed it in {attempts} attempt(s). Score: {score}")
            return

    print(f"Out of attempts! The number was {secret}. Score: 0")


if __name__ == "__main__":
    play_guessing_game()