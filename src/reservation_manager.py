"""Reservation manager module."""

from src.file_manager import load_data, save_data
from src.reservation import Reservation

RESERVATIONS_FILE = "data/reservations.json"


class ReservationManager:
    """Manages reservation operations such as creating reservations."""

    def create_reservation(self, reservation: Reservation) -> None:
        """Create a new reservation and store it in the JSON file."""
        reservations = load_data(RESERVATIONS_FILE)

        if any(
            r["reservation_id"] == reservation.reservation_id
            for r in reservations
        ):
            raise ValueError("Reservation ID already exists.")

        reservations.append(reservation.to_dict())
        save_data(RESERVATIONS_FILE, reservations)
