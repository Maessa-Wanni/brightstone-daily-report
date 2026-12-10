class InvalidCsvError(Exception):
    """Raised when the CSV file is missing, unreadable, or has invalid data."""


class MissingColumnError(Exception):
    """Raised when required columns are missing from the CSV header."""


class ReportError(Exception):
    """Base exception for report tool errors."""

    @classmethod
    def check_order(cls, order: object) -> None:
        """Validate order attributes once in a single place."""
        quantity = getattr(order, "quantity", None)
        price = getattr(order, "price", None)
        if quantity is None or price is None:
            raise cls("Missing quantity or price on order.")
        if quantity <= 0 or price < 0:
            raise cls(f"Invalid quantity ({quantity}) or price ({price}).")
