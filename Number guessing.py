import random
import sys

DIFFICULTIES = {
    "1": ("Easy", 1, 50, 8),
    "2": ("Medium", 1, 100, 10),
    "3": ("Hard", 1, 200, 12),
}


def hot_cold_hint(guess: int, secret: int, last_distance: float | None) -> tuple[str, float]:
    dist = abs(guess - secret)
    if dist == 0:
        return "You got it!", 0.0

    if dist <= 5:
        hint = "Burning Hot!"
    elif dist <= 15:
        hint = "Warm"
    elif dist <= 40:
        hint = "Cool"
    else:
        hint = "Ice Cold"

    if last_distance is None:
        return hint, float(dist)

    if dist < last_distance:
        trend = " Getting warmer!"
    elif dist > last_distance:
        trend = " Getting colder!"
    else:
        trend = " Same distance - try a different number."

    return f"{hint}{trend}", float(dist)


def play_round(name: str, low: int, high: int, max_attempts: int) -> bool:
    secret = random.randint(low, high)
    last_distance: float | None = None

    print(f"Hello, {name}! I'm thinking of a number between {low} and {high}. You have {max_attempts} attempts.")

    for attempt_num in range(1, max_attempts + 1):
        raw = input(f"Guess {attempt_num} ({max_attempts - attempt_num + 1} left): ").strip()

        try:
            guess = int(raw)
        except ValueError:
            print("Please enter a valid number.")
            continue

        if guess < low or guess > high:
            print(f"Please enter a number between {low} and {high}.")
            continue

        if guess == secret:
            print(f"Great job, {name}! You guessed the right number in {attempt_num} attempts.")
            return True

        hint, last_distance = hot_cold_hint(guess, secret, last_distance)
        print(hint)

    print(f"Sorry, {name}, you've run out of attempts. The number was {secret}.")
    return False


def choose_difficulty() -> tuple[str, int, int, int]:
    print("Choose a difficulty level:")
    print("1. Easy")
    print("2. Medium")
    print("3. Hard")

    choice = input("Enter 1, 2, or 3: ").strip()
    if choice not in DIFFICULTIES:
        print("Invalid choice. Defaulting to Easy.")
        choice = "1"

    return DIFFICULTIES[choice]


def main() -> None:
    name = input("What is your name? ").strip()
    if not name:
        name = "Player"

    streak = 0
    best_streak = 0

    while True:
        label, low, high, max_attempts = choose_difficulty()
        print(f"Difficulty set to {label}.")

        if play_round(name, low, high, max_attempts):
            streak += 1
            best_streak = max(best_streak, streak)
        else:
            streak = 0

        play_again = input("Do you want to play again? (yes/no): ").strip().lower()
        if play_again != "yes":
            break

    print(f"Thanks for playing, {name}! Your best streak was {best_streak}.")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nGame interrupted. Thanks for playing!")
        sys.exit(0)

