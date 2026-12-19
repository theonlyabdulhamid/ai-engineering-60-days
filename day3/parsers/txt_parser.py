from .protocols import Parser


class TXTParser(Parser):
    def parse(self, content: str) -> dict:
        return {"text": content}
