
class Inventory:
    def __init__(self):
        self.products = {}

    def add_product(self, product):
        if product.product_id in self.products:
            raise ValueError("Product already exists.")

        self.products[product.product_id] = product

    def remove_product(self, product_id):
        if product_id not in self.products:
            raise ValueError("Product not found.")

        del self.products[product_id]

    def find_product(self, product_id):
        return self.products.get(product_id)

    def display_products(self):
        if not self.products:
            print("Inventory is empty.")
            return

        for product in self.products.values():
            print(product.get_details())
