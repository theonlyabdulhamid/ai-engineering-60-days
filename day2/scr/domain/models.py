from dataclasses import dataclass


@dataclass
class Document:
    filename: str
    file_size: int
    file_path: str | None = None
    is_processed: bool = False
    content: str | None = None


@dataclass
class ValidationError:
    filename: str
    rule: str
    message: str
    severity: str = "error"


@dataclass
class Report:
    total_files: int
    successful_files: int
    failed_files: int
    errrors: list[ValidationError]
