# Raised when the CSV file is missing, unreadable, or has invalid data.
class InvalidCsvError(Exception):
    pass


# Raised when required columns are missing from the CSV header
class MissingColumnError(Exception):
    pass


# Base exception for report tool errors
class ReportError(Exception):
    # @classmethod receives the class itself as `cls` instead of an instance (`self`).
    @classmethod
    def check_order(cls, order: object) -> None:
        # Validate order attributes once in a single place
        # Type as `object` to keep coupling loose and allow simple test doubles;
        # getattr returns None safely instead of raising AttributeError if missing
        quantity = getattr(order, "quantity", None)
        price = getattr(order, "price", None)
        if quantity is None or price is None:
            raise cls("Missing quantity or price on order.")
        if quantity <= 0 or price < 0:
            raise cls(f"Invalid quantity ({quantity}) or price ({price}).")
