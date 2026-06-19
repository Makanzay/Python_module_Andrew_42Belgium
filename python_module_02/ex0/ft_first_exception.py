#! /usr/bin/env python3

def input_temperature(temp_str: str) -> int:
    return int(temp_str)


def test_temperature() -> None:
    print("=== Garden Temperature ===", "\n")

    tests: list[str] = ["25", "abc"]

    for value in tests:
        print(f"Input data is '{value}'")

        try:
            temperature = input_temperature(value)
            print(f"Temperature is now {temperature}°C")

        except Exception as error:
            print(f"Caught input_temperature error: {error}")
        print("\n")

    print("All tests completed - program didn't crash!")


def main() -> None:
    test_temperature()


if __name__ == "__main__":
    main()
