from .parsers.csv_parser import CSVParser


class TestCSVParser(CSVParser):
    def test_parse(self):
        csv_content = """name,age
Abdulhamid,24
John,30"""
        return CSVParser().parse(
            csv_content
        )  # Output: {'rows': [{'name': 'Abdulhamid', 'age': '24'}, {'name': 'John', 'age': '30'}]}


print(
    TestCSVParser().test_parse()
)  # Output: {'rows': [{'name': 'Abdulhamid', 'age': '24'}, {'name': 'John', 'age': '30'}]}
