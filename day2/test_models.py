from scr.domain.models import Document, Report, ValidationError

document = Document(
    filename="employee_records.csv",
    file_size=15000,
    file_path="/data/employee_records.csv",
    is_processed=True,
    content="ID,Name,Department\n001,John,IT",
)

print(document.filename)  # Output: employee_records.csv
print(document.file_size)  # Output: 15000
print(document.file_path)  # Output: /data/employee_records.csv
print(document.is_processed)  # Output: True

# validation error example
error = ValidationError(
    filename="employee_records.csv",
    rule="MissingHeader",
    message="The CSV file is missing the required header.",
    severity="error",
)
print(error.filename)  # Output: employee_records.csv
print(error.rule)  # Output: MissingHeader
print(error.message)  # Output: The CSV file is missing the required header.
print(error.severity)  # Output: error

# report example`
report = Report(total_files=10, successful_files=8, failed_files=2, errrors=[error])
print(f"Total files: {report.total_files}")  # Output: Total files: 10
print(f"Successful files: {report.successful_files}")  # Output: Successful files: 8
print(f"Failed files: {report.failed_files}")  # Output: Failed files: 2

for err in report.errrors:
    print(f"Error {err.filename}- {err.message}")
