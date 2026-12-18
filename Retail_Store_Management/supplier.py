
class Supplier:
    """Represent a supplier for the retail store."""

    def __init__(self, supplier_id, name, phone, email):
        self.supplier_id = supplier_id
        self.name = name
        self.phone = phone
        self.email = email

    def update_phone(self, new_phone):
        self.phone = new_phone

    def update_email(self, new_email):
        self.email = new_email

    def update_name(self, new_name):
        self.name = new_name

    def get_details(self):
        return (
            f"Supplier ID: {self.supplier_id}, "
            f"Name: {self.name}, "
            f"Phone: {self.phone}, "
            f"Email: {self.email}"
        )
