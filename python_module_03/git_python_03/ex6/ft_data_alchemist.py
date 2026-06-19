#! /usr/bin/env python3


import random


def main() -> None:
    print("=== Game Data Alchemist ===")

    initial_players = ['Alice', 'bob', 'Charlie', 'dylan', 'Emma',
                       'Gregory', 'john', 'kevin', 'Liam']
    print(f"Initial list of players: {initial_players}")

    # List comprehensions
    capitalized = [name.capitalize() for name in initial_players]
    print(f"New list with all names capitalized: {capitalized}")

    only_cap = [name for name in initial_players if name[0].isupper()]
    print(f"New list of capitalized names only: {only_cap}")

    # Dict comprehension
    scores = {name: random.randint(50, 999) for name in capitalized}
    print(f"Score dict: {scores}")

    avg = sum(scores.values()) / len(scores)
    print(f"Score average is {avg:.2f}")

    high_scores = {k: v for k, v in scores.items() if v > avg}
    print(f"High scores: {high_scores}")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nProgram interrupted by user")
    except Exception as e:
        print(f"Unexpected error: {e}")
