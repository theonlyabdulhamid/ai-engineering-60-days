from typing import Protocol


class Parser(Protocol):
    def parse(self, content: str) -> dict: ...
