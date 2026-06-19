#! /usr/bin/env python3


import random

ACHIEVEMENTS: list[str] = [
    "Crafting Genius", "World Savior", "Master Explorer", "Collector Supreme",
    "Untouchable", "Boss Slayer", "Strategist", "Survivor", "Treasure Hunter",
    "First Steps", "Speed Runner", "Sharp Mind", "Hidden Path Finder"
]


def gen_player_achievements() -> set[str]:
    """
    Generate a random set of achievements for one player.
    """
    num: int = random.randint(3, 6)
    return set(random.sample(ACHIEVEMENTS, num))


def main() -> None:
    print("=== Achievement Tracker System ===\n")

    players: set[str] = {"Alice", "Bob", "Charlie", "Dylan"}

    achievements: dict[str, set[str]] = {
        player: gen_player_achievements()
        for player in players
    }

    for player, ach_set in achievements.items():
        print(f"Player {player}: {ach_set}")

    print()

    all_achievements: set[str] = set.union(*achievements.values())
    print(f"All distinct achievements: {all_achievements}")

    common_achievements: set[str] = set.intersection(*achievements.values())
    print(f"\nCommon achievements: {common_achievements}")

    print()

    for player, ach_set in achievements.items():
        others: set[str] = set.union(
            *(value for name, value in achievements.items() if name != player)
        )

        unique: set[str] = ach_set.difference(others)
        print(f"Only {player} has: {unique}")

    print()

    for player, ach_set in achievements.items():
        missing: set[str] = all_achievements.difference(ach_set)
        print(f"{player} is missing: {missing}")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nProgram interrupted by user")
    except Exception as e:
        print(f"Unexpected error: {e}")
