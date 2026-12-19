import csv

from .protocols import Parser


class CSVParser(Parser):
    def parse(self, content: str) -> dict:
        result = []
        reader = csv.DictReader(content.splitlines())
        result = list(reader)
        return {"rows": result}
