from day3.parsers.csv_parser import CSVParser
from day3.parsers.json_parser import JSONParser
from day3.parsers.txt_parser import TXTParser


def process_document(parser, content):
    return parser.parse(content)


# Test TXTParser
txt_content = "Hello AI Engineering"
print("TXT:", process_document(TXTParser(), txt_content))


# Test CSVParser
csv_content = """name,age
Abdulhamid,24
John,30"""

print("CSV:", process_document(CSVParser(), csv_content))


# Test JSONParser
json_content = '{"name": "Abdulhamid", "age": 24}'

print("JSON:", process_document(JSONParser(), json_content))
