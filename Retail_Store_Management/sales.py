
class Sales:
    def __init__(self):
        self.sales_records = []

    def calculate_total(self, product, quantity):
        if quantity <= 0:
            raise ValueError("Quantity must be positive.")

        return product.price * quantity

    def record_sale(self, product, quantity):
        if quantity <= 0:
            raise ValueError("Quantity must be positive.")

        if quantity > product.quantity:
            raise ValueError("Insufficient stock.")

        total = self.calculate_total(product, quantity)
        product.remove_stock(quantity)

        sale = {
            "product_id": product.product_id,
            "product_name": product.name,
            "quantity": quantity,
            "total": total
        }

        self.sales_records.append(sale)
        return total

    def display_sales(self):
        if not self.sales_records:
            print("No sales recorded yet.")
            return

        for sale in self.sales_records:
            print(sale)

    def get_total_revenue(self):
        return sum(
            sale["total"] for sale in self.sales_records
        )
