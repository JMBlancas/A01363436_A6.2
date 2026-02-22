"""Hotel manager module."""

from src.file_manager import load_data, save_data
from src.hotel import Hotel

HOTELS_FILE = "data/hotels.json"


class HotelManager:
    """Manages hotel operations such as creating and deleting hotels."""

    def create_hotel(self, hotel: Hotel) -> None:
        """Create a new hotel and store it in the JSON file."""
        hotels = load_data(HOTELS_FILE)

        if any(h["hotel_id"] == hotel.hotel_id for h in hotels):
            raise ValueError("Hotel ID already exists.")

        hotels.append(hotel.to_dict())
        save_data(HOTELS_FILE, hotels)

    def delete_hotel(self, hotel_id: str) -> None:
        """Delete a hotel by its ID."""
        hotels = load_data(HOTELS_FILE)
        updated_hotels = [
            hotel for hotel in hotels if hotel["hotel_id"] != hotel_id
        ]
        save_data(HOTELS_FILE, updated_hotels)
