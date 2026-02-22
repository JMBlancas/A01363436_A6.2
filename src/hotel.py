"""Hotel model module."""


class Hotel:
    """Represents a hotel with categorized rooms."""

    def __init__(
        self,
        hotel_id: str,
        name: str,
        location: str,
        standard_rooms: int,
        deluxe_rooms: int,
        suite_rooms: int,
    ) -> None:
        if standard_rooms < 0 or deluxe_rooms < 0 or suite_rooms < 0:
            raise ValueError("Room counts cannot be negative.")

        self.hotel_id = hotel_id
        self.name = name
        self.location = location
        self.standard_rooms = standard_rooms
        self.deluxe_rooms = deluxe_rooms
        self.suite_rooms = suite_rooms

    def to_dict(self) -> dict:
        """Convert hotel to dictionary."""
        return {
            "hotel_id": self.hotel_id,
            "name": self.name,
            "location": self.location,
            "standard_rooms": self.standard_rooms,
            "deluxe_rooms": self.deluxe_rooms,
            "suite_rooms": self.suite_rooms,
        }
