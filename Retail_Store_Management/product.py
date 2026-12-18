
class Product:
    def __init__(self, product_id, name, price, quantity):
        self.product_id = product_id
        self.name = name
        self.price = price
        self.quantity = quantity

    def update_price(self, new_price):
        """Update the product price."""
        if new_price <= 0:
            raise ValueError("Price must be greater than zero.")

        self.price = new_price

    def add_stock(self, amount):
        """Add stock to the product."""
        if amount <= 0:
            raise ValueError("Amount must be positive.")

        self.quantity += amount

    def remove_stock(self, amount):
        """Remove stock from the product."""
        if amount <= 0:
            raise ValueError("Amount must be positive.")

        if amount > self.quantity:
            raise ValueError("Not enough stock available.")

        self.quantity -= amount

    def get_details(self):
        """Return product information."""
        return (
            f"ID: {self.product_id}, "
            f"Name: {self.name}, "
            f"Price: €{self.price:.2f}, "
            f"Quantity: {self.quantity}"
        )
