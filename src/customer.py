"""Customer model module."""


class Customer:
    """Represents a hotel customer."""

    def __init__(self, customer_id: str, name: str, email: str) -> None:
        if "@" not in email:
            raise ValueError("Invalid email address.")

        self.customer_id = customer_id
        self.name = name
        self.email = email

    def to_dict(self) -> dict:
        """Convert customer to dictionary."""
        return {
            "customer_id": self.customer_id,
            "name": self.name,
            "email": self.email,
        }
