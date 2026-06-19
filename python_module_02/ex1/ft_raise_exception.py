#!/usr/bin/env python3


def input_temperature(temp_str: str) -> int:
    temperature = int(temp_str)

    if temperature > 40:
        raise ValueError(
            f"{temperature}°C is too hot for plants (max 40°C)"
        )

    if temperature < 0:
        raise ValueError(
            f"{temperature}°C is too cold for plants (min 0°C)"
        )

    return temperature


def test_temperature() -> None:
    print("=== Garden Temperature Checker ===", end="\n\n")

    tests = ["25", "abc", "100", "-50"]

    for value in tests:
        print(f"Input data is '{value}'")

        try:
            temperature = input_temperature(value)
            print(f"Temperature is now {temperature}°C")

        except Exception as error:
            print(f"Caught input_temperature error: {error}")
        print()
    print("All tests completed - program didn't crash!")


def main() -> None:
    test_temperature()


if __name__ == "__main__":
    main()
