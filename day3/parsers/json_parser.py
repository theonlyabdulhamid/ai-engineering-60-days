import json

from .protocols import Parser


class JSONParser(Parser):
    def parse(self, content: str) -> dict:
        data = json.loads(content)
        return {"data": data}
