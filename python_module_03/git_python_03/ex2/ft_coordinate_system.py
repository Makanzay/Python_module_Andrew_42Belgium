#!/usr/bin/env python3

import math


def get_player_pos() -> tuple[float, float, float]:
    while True:
        coords = input("Enter new coordinates as "
                       "floats in format 'x,y,z': ").strip()
        parts = coords.split(',')

        if len(parts) != 3:
            print("Invalid syntax")
            continue

        try:
            converted = []
            for part in parts:
                current_part = part.strip()
                try:
                    converted.append(float(current_part))
                except ValueError as e:
                    print(f"Error on parameter '{current_part}': {e}")
                    raise ValueError("Invalid syntax")
            return (converted[0], converted[1], converted[2])
        except ValueError:
            continue


def main() -> None:
    print("=== Game Coordinate System ===", end="\n\n")

    print("Get a first set of coordinates")
    pos1: tuple[float, float, float] = get_player_pos()
    print(f"Got a first tuple: {pos1}")
    print(f"It includes: X={pos1[0]}, Y={pos1[1]}, Z={pos1[2]}")

    dist_center: float = math.sqrt(pos1[0]**2 + pos1[1]**2 + pos1[2]**2)
    print(f"Distance to center: {dist_center:.4f}")

    print()

    print("Get a second set of coordinates")
    pos2: tuple[float, float, float] = get_player_pos()

    dist: float = math.sqrt((pos2[0] - pos1[0])**2 + (pos2[1] - pos1[1])**2 +
                            (pos2[2] - pos1[2])**2)
    print(f"Distance between the 2 sets of coordinates: {dist:.4f}")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nProgram interrupted by user")
    except Exception as e:
        print(f"Unexpected error: {e}")
