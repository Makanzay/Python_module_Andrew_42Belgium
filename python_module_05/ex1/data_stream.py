#!/usr/bin/env python3

import typing
import abc


class DataProcessor(abc.ABC):

    def __init__(self) -> None:
        self._store: list[str] = []
        self._rank: int = 0
        self._total: int = 0

    @abc.abstractmethod
    def validate(self, data: typing.Any) -> bool:
        pass

    @abc.abstractmethod
    def ingest(self, data: typing.Any) -> None:
        pass

    def output(self) -> tuple[int, str]:
        rank, value = self._store[0].split(":", 1)
        self._store.pop(0)
        return int(rank), value.strip()

    def _push(self, value: str) -> None:
        self._store.append(f"{self._rank}:{value}")
        self._rank += 1
        self._total += 1

    def remaining(self) -> int:
        return len(self._store)

    def total(self) -> int:
        return self._total

    @property
    def name(self) -> str:
        # Insert a space before each capital letter after the first
        # e.g. "NumericProcessor" -> "Numeric Processor"
        raw = self.__class__.__name__
        result = raw[0]
        for ch in raw[1:]:
            if ch.isupper():
                result += " "
            result += ch
        return result


NumericInput = typing.Union[int, float, list[typing.Union[int, float]]]


class NumericProcessor(DataProcessor):

    def validate(self, data: typing.Any) -> bool:
        if isinstance(data, (int, float)) and not isinstance(data, bool):
            return True
        if isinstance(data, list):
            return all(
                isinstance(x, (int, float)) and not isinstance(x, bool)
                for x in data
            )
        return False

    def ingest(self, data: typing.Any) -> None:
        if not self.validate(data):
            raise TypeError("Improper numeric data")
        if isinstance(data, list):
            for item in data:
                self._push(str(item))
        else:
            self._push(str(data))


TextInput = typing.Union[str, list[str]]


class TextProcessor(DataProcessor):

    def validate(self, data: typing.Any) -> bool:
        if isinstance(data, str):
            return True
        if isinstance(data, list):
            return all(isinstance(x, str) for x in data)
        return False

    def ingest(self, data: TextInput) -> None:
        if not self.validate(data):
            raise TypeError("Improper text data")
        if isinstance(data, list):
            for item in data:
                self._push(item)
        else:
            self._push(data)


LogEntry = dict[str, str]
LogInput = typing.Union[LogEntry, list[LogEntry]]


class LogProcessor(DataProcessor):

    def validate(self, data: typing.Any) -> bool:
        if isinstance(data, dict):
            return (
                all(isinstance(k, str) and isinstance(v, str)
                    for k, v in data.items())
                and "log_level" in data
                and "log_message" in data
            )
        if isinstance(data, list):
            return all(
                isinstance(entry, dict)
                and all(isinstance(k, str) and isinstance(v, str)
                        for k, v in entry.items())
                and "log_level" in entry
                and "log_message" in entry
                for entry in data
            )
        return False

    def ingest(self, data: LogInput) -> None:
        if not self.validate(data):
            raise TypeError("Improper log data")
        entries = data if isinstance(data, list) else [data]
        for entry in entries:
            self._push(f"{entry['log_level']}: {entry['log_message']}")


class DataStream:

    def __init__(self) -> None:
        # The list keeps registration order — first match wins
        self._processors: list[DataProcessor] = []

    def register_processor(self, proc: DataProcessor) -> None:
        self._processors.append(proc)

    def process_stream(self, stream: list[typing.Any]) -> None:

        for element in stream:
            handled = False
            for proc in self._processors:
                if proc.validate(element):
                    proc.ingest(element)
                    handled = True
                    break
            if not handled:
                print(
                    f"DataStream error - "
                    f"Can't process element in stream: {element}"
                )

    def print_processors_stats(self) -> None:
        print("== DataStream statistics ==")
        if not self._processors:
            print("No processor found, no data")
            return
        for proc in self._processors:
            print(
                f"{proc.name}: "
                f"total {proc.total()} items processed, "
                f"remaining {proc.remaining()} on processor"
            )


def test_processors() -> None:
    print("=== Code Nexus - Data Stream ===")

    stream = DataStream()

    print("\nInitialize Data Stream...")
    stream.print_processors_stats()

    print("\nRegistering Numeric Processor")
    stream.register_processor(NumericProcessor())

    batch: list[typing.Any] = [
        "Hello world",
        [3.14, -1, 2.71],
        [
            {"log_level": "WARNING",
             "log_message": "Telnet access! Use ssh instead"},
            {"log_level": "INFO",
             "log_message": "User wil is connected"},
        ],
        42,
        ["Hi", "five"],
    ]
    print(f"Send first batch of data on stream: {batch}")
    stream.process_stream(batch)
    stream.print_processors_stats()

    print("\nRegistering other data processors")
    stream.register_processor(TextProcessor())
    stream.register_processor(LogProcessor())

    print("Send the same batch again")
    stream.process_stream(batch)
    stream.print_processors_stats()

    processors = stream._processors
    num_p, txt_p, log_p = processors[0], processors[1], processors[2]

    print("\nConsume some elements from the data processors: "
          "Numeric 3, Text 2, Log 1")
    for _ in range(3):
        num_p.output()
    for _ in range(2):
        txt_p.output()
    for _ in range(1):
        log_p.output()

    stream.print_processors_stats()


if __name__ == "__main__":
    try:
        test_processors()
    except Exception as e:
        print(f"Test scenario error: {e}")
    except KeyboardInterrupt:
        print("Test scenario interrupted by user")
