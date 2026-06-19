#! /usr/bin/env python3


import random
from typing import Generator

players = ["bob", "alice", "charlie", "dylan"]
actions = ["run", "eat", "sleep", "grab", "move",
           "climb", "swim", "release", "use"]


def gen_event() -> Generator[tuple[str, str], None, None]:
    while True:
        name = random.choice(players)
        action = random.choice(actions)
        yield (name, action)


def consume_event(event_list: list[tuple[str, str]]) -> Generator[
     tuple[str, str], None, None]:
    while event_list:
        idx = random.randint(0, len(event_list)-1)
        event = event_list.pop(idx)
        yield event


def main() -> None:
    print("=== Game Data Stream Processor ===")

    event_gen: Generator[tuple[str, str], None, None] = gen_event()
    for i in range(1000):
        name, action = next(event_gen)
        if i < 15 or i > 985:  # Show some + last ones
            print(f"Event {i}: Player {name} did action {action}")
    print()
    events_list: list[tuple[str, str]] = [next(gen_event()) for _ in range(10)]
    print(f"\nBuilt list of 10 events: {events_list}")

    print("\nConsuming events:")
    consumer: Generator[tuple[str, str], None, None] = consume_event(
        events_list)
    for event in consumer:
        print(f"Got event from list: {event}")
        print(f"Remains in list: {events_list}")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nProgram interrupted by user")
    except Exception as e:
        print(f"Unexpected error: {e}")
