from .parsers.json_parser import JSONParser

json_content = '{"name": "Abdulhamid", "age": 24}'

parser = JSONParser()
print(parser.parse(json_content))
