from .parsers.txt_parser import TXTParser

print(
    TXTParser().parse("Hello AI Engineering!")
)  # Output: {'text': 'Hello AI Engineering!'}
