class InvalidCsvError(Exception):
    """Raised when the CSV file is missing, unreadable, or has invalid data."""


class MissingColumnError(Exception):
    """Raised when required columns are missing from the CSV header."""
