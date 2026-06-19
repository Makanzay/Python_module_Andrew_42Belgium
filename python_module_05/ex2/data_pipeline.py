#!/usr/bin/env python3

import abc
import typing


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

    def ingest(self, data: NumericInput) -> None:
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


class ExportPlugin(typing.Protocol):
    def process_output(
        self,
        data: list[tuple[int, str]]
    ) -> None:
        pass


class CSVExportPlugin:

    def process_output(
        self,
        data: list[tuple[int, str]]
    ) -> None:
        if not data:
            return
        row: str = ",".join(value for _, value in data)
        print(f"CSV Output:\n{row}")


class JSONExportPlugin:

    def process_output(
        self,
        data: list[tuple[int, str]]
    ) -> None:
        if not data:
            return
        # Build key:value pairs and wrap in braces
        pairs = ", ".join(
            f'"item_{rank}": "{value}"'
            for rank, value in data
        )
        print(f"JSON Output:\n{{{pairs}}}")


class DataStream:

    def __init__(self) -> None:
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

    def output_pipeline(
        self,
        nb: int,
        plugin: ExportPlugin
    ) -> None:

        for proc in self._processors:
            batch: list[tuple[int, str]] = []
            for _ in range(min(nb, proc.remaining())):
                batch.append(proc.output())
            if batch:
                plugin.process_output(batch)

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


def test_pipeline() -> None:
    print("=== Code Nexus - Data Pipeline ===")

    stream = DataStream()

    print("\nInitialize Data Stream...")
    stream.print_processors_stats()

    print("\nRegistering Processors")
    stream.register_processor(NumericProcessor())
    stream.register_processor(TextProcessor())
    stream.register_processor(LogProcessor())

    batch1: list[typing.Any] = [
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
    print(f"Send first batch of data on stream: {batch1}")
    stream.process_stream(batch1)
    stream.print_processors_stats()

    # Export 3 items per processor via CSV
    print("\nSend 3 processed data from each processor to a CSV plugin:")
    stream.output_pipeline(3, CSVExportPlugin())
    stream.print_processors_stats()

    # Second batch
    batch2: list[typing.Any] = [
        21,
        ["I love AI", "LLMs are wonderful", "Stay healthy"],
        [
            {"log_level": "ERROR",
             "log_message": "500 server crash"},
            {"log_level": "NOTICE",
             "log_message": "Certificate expires in 10 days"},
        ],
        [32, 42, 64, 84, 128, 168],
        "World hello",
    ]
    print(f"\nSend another batch of data: {batch2}")
    stream.process_stream(batch2)
    stream.print_processors_stats()

    print("\nSend 5 processed data from each processor to a JSON plugin:")
    stream.output_pipeline(5, JSONExportPlugin())
    stream.print_processors_stats()


if __name__ == "__main__":
    try:
        test_pipeline()
    except Exception as e:
        print(f"Error during testing: {e}")
    except KeyboardInterrupt:
        print("Testing interrupted by user")
