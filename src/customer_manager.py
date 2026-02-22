"""Customer manager module."""

from src.file_manager import load_data, save_data
from src.customer import Customer

CUSTOMERS_FILE = "data/customers.json"


class CustomerManager:
    """Manages customer operations such as creating customers."""

    def create_customer(self, customer: Customer) -> None:
        """Create a new customer and store it in the JSON file."""
        customers = load_data(CUSTOMERS_FILE)

        if any(c["customer_id"] == customer.customer_id for c in customers):
            raise ValueError("Customer ID already exists.")

        customers.append(customer.to_dict())
        save_data(CUSTOMERS_FILE, customers)
