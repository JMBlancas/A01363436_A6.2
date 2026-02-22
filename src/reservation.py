"""Reservation model module."""

ROOM_PRICES = {
    "standard": 100,
    "deluxe": 200,
    "suite": 300,
}


class Reservation:
    """Represents a reservation."""

    def __init__(
        self,
        reservation_id: str,
        customer_id: str,
        hotel_id: str,
        room_type: str,
        nights: int,
    ) -> None:
        if room_type not in ROOM_PRICES:
            raise ValueError("Invalid room type.")

        if nights <= 0:
            raise ValueError("Nights must be greater than zero.")

        self.reservation_id = reservation_id
        self.customer_id = customer_id
        self.hotel_id = hotel_id
        self.room_type = room_type
        self.nights = nights
        self.total_cost = nights * ROOM_PRICES[room_type]

    def to_dict(self) -> dict:
        """Convert reservation to dictionary."""
        return {
            "reservation_id": self.reservation_id,
            "customer_id": self.customer_id,
            "hotel_id": self.hotel_id,
            "room_type": self.room_type,
            "nights": self.nights,
            "total_cost": self.total_cost,
        }
