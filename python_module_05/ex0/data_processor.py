#!/usr/bin/env python3

import abc
import typing


class DataProcessor(abc.ABC):
    """
    Class store and rarnk items
    """

    def __init__(self) -> None:
        self._store: list[str] = []
        self._rank: int = 0

    @abc.abstractmethod
    def validate(self, data: typing.Any) -> bool:
        pass

    @abc.abstractmethod
    def ingest(self, data: typing.Any) -> None:
        pass

    def output(self) -> tuple[int, str]:
        """
       FIFO output
        """
        rank, value = self._store[0].split(":", 1)
        self._store.pop(0)
        return int(rank), value.strip()

    def _push(self, value: str) -> None:
        """Store string n Rank"""
        self._store.append(f"{self._rank}:{value}")
        self._rank += 1

    def remaining(self) -> int:
        return len(self._store)


NumericInput = typing.Union[int, float, list[typing.Union[int, float]]]


class NumericProcessor(DataProcessor):

    def validate(self, data: typing.Any) -> bool:
        if isinstance(data, (int, float)) and not isinstance(data, bool):
            return True
        elif isinstance(data, list):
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
        elif isinstance(data, list):
            for item in data:
                self._push(item)
        else:
            self._push(data)


LogEntry = dict[str, str]
LogInput = typing.Union[LogEntry, list[LogEntry]]


class LogProcessor(DataProcessor):
    """dict[str,str] with 'log_level'/'log_message'or lists """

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

    def ingest(self, data: typing.Union[LogEntry, list[LogEntry]]) -> None:
        if not self.validate(data):
            raise TypeError("Improper log data")
        entries = data if isinstance(data, list) else [data]
        for entry in entries:
            self._push(f"{entry['log_level']}: {entry['log_message']}")


def test_processors() -> None:
    print("=== Code Nexus - Data Processor ===")

    print("\nTesting Numeric Processor...")
    num_proc = NumericProcessor()

    print(f" Trying to validate input '42': {num_proc.validate(42)}")
    print(f" Trying to validate input 'Hello': {num_proc.validate('Hello')}")

    print(" Test invalid ingestion of string 'foo' without prior validation:")
    try:
        num_proc.ingest("foo")
    except TypeError as e:
        print(f"  Got exception: {e}")

    data_num = [1, 2, 3, 4, 5]
    print(f" Processing data: {data_num}")
    num_proc.ingest(data_num)

    n_extract = 3
    print(f" Extracting {n_extract} values...")
    for _ in range(n_extract):
        rank, val = num_proc.output()
        print(f"  Numeric value {rank}: {val}")

    print("\nTesting Text Processor...")
    txt_proc = TextProcessor()

    print(f" Trying to validate input '42': {txt_proc.validate(42)}")

    data_txt = ["Hello", "Nexus", "World"]
    print(f" Processing data: {data_txt}")
    txt_proc.ingest(data_txt)

    print(" Extracting 1 value...")
    rank, val = txt_proc.output()
    print(f"  Text value {rank}: {val}")

    print("\nTesting Log Processor...")
    log_proc = LogProcessor()

    print(f" Trying to validate input 'Hello': {log_proc.validate('Hello')}")

    data_log: list[LogEntry] = [
        {"log_level": "NOTICE", "log_message": "Connection to server"},
        {"log_level": "ERROR", "log_message": "Unauthorized access!!"},
    ]
    print(f" Processing data: {data_log}")
    log_proc.ingest(data_log)

    print(" Extracting 2 values...")
    for _ in range(2):
        rank, val = log_proc.output()
        print(f"  Log entry {rank}: {val}")


if __name__ == "__main__":
    try:
        test_processors()
    except Exception as e:
        print(f"Error during testing: {e}")
    except KeyboardInterrupt:
        print("Testing interrupted by user.")
