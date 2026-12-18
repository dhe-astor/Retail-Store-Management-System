
"""Retail store menu program."""

from product import Product
from supplier import Supplier
from inventory import Inventory
from sales import Sales
from storage import save_products, load_products


inventory = Inventory()
sales = Sales()
suppliers = []
load_products(inventory)


def get_positive_integer(message):
    while True:
        try:
            value = int(input(message))

            if value <= 0:
                print("Please enter a number greater than zero.")
            else:
                return value

        except ValueError:
            print("Invalid input. Please enter a whole number.")


def get_positive_float(message):
    while True:
        try:
            value = float(input(message))

            if value <= 0:
                print("Please enter an amount greater than zero.")
            else:
                return value

        except ValueError:
            print("Invalid input. Please enter a valid number.")


def add_product():
    print("\n--- Add New Product ---")

    product_id = input("Enter product ID: ").strip()
    name = input("Enter product name: ").strip()

    if not product_id or not name:
        print("Product ID and name cannot be empty.")
        return

    price = get_positive_float("Enter product price (€): ")
    quantity = get_positive_integer("Enter initial quantity: ")

    product = Product(product_id, name, price, quantity)

    try:
        inventory.add_product(product)
        save_products(inventory)
        print("Product added successfully!")

    except ValueError as error:
        print(f"Error: {error}")


def view_products():
    print("\n--- Product Inventory ---")
    inventory.display_products()


def search_product():
    print("\n--- Search Product ---")

    product_id = input("Enter product ID: ").strip()
    product = inventory.find_product(product_id)

    if product:
        print(product.get_details())
    else:
        print("Product not found.")


def update_product_price():
    print("\n--- Update Product Price ---")

    product_id = input("Enter product ID: ").strip()
    product = inventory.find_product(product_id)

    if product:
        print(f"Current price: €{product.price:.2f}")

        new_price = get_positive_float("Enter new price (€): ")

        try:
            product.update_price(new_price)
            save_products(inventory)
            print("Product price updated successfully!")

        except ValueError as error:
            print(f"Error: {error}")

    else:
        print("Product not found.")


def add_stock():
    print("\n--- Add Stock ---")

    product_id = input("Enter product ID: ").strip()
    product = inventory.find_product(product_id)

    if product:
        amount = get_positive_integer("Enter quantity to add: ")

        try:
            product.add_stock(amount)
            save_products(inventory)
            print("Stock added successfully!")
            print(f"New stock: {product.quantity}")

        except ValueError as error:
            print(f"Error: {error}")

    else:
        print("Product not found.")


def remove_stock():
    print("\n--- Remove Stock ---")

    product_id = input("Enter product ID: ").strip()
    product = inventory.find_product(product_id)

    if product:
        amount = get_positive_integer("Enter quantity to remove: ")

        try:
            product.remove_stock(amount)
            save_products(inventory)
            print("Stock removed successfully!")
            print(f"Remaining stock: {product.quantity}")

        except ValueError as error:
            print(f"Error: {error}")

    else:
        print("Product not found.")


def register_supplier():
    print("\n--- Register Supplier ---")

    supplier_id = input("Enter supplier ID: ").strip()
    name = input("Enter supplier name: ").strip()
    phone = input("Enter phone number: ").strip()
    email = input("Enter email address: ").strip()

    if not all([supplier_id, name, phone, email]):
        print("All supplier details are required.")
        return

    for supplier in suppliers:
        if supplier.supplier_id == supplier_id:
            print("Supplier ID already exists.")
            return

    supplier = Supplier(supplier_id, name, phone, email)
    suppliers.append(supplier)

    print("Supplier registered successfully!")


def view_suppliers():
    print("\n--- Supplier List ---")

    if not suppliers:
        print("No suppliers registered yet.")
        return

    for supplier in suppliers:
        print(supplier.get_details())


def record_sale():
    print("\n--- Record Sale ---")

    product_id = input("Enter product ID: ").strip()
    product = inventory.find_product(product_id)

    if product:
        print(product.get_details())

        quantity = get_positive_integer(
            "Enter quantity to purchase: "
        )

        try:
            total = sales.record_sale(product, quantity)
            save_products(inventory)

            print("\nSale completed successfully!")
            print(f"Product: {product.name}")
            print(f"Quantity: {quantity}")
            print(f"Total bill: €{total:.2f}")
            print(f"Remaining stock: {product.quantity}")

        except ValueError as error:
            print(f"Error: {error}")

    else:
        print("Product not found.")


def view_sales():
    print("\n--- Sales Records ---")
    sales.display_sales()


def view_revenue():
    print("\n--- Total Revenue ---")

    revenue = sales.get_total_revenue()

    print(f"Total revenue: €{revenue:.2f}")


def display_menu():
    print("\n" + "=" * 45)
    print("       RETAIL STORE MANAGEMENT SYSTEM")
    print("=" * 45)

    print("1.  Add a new product")
    print("2.  View all products")
    print("3.  Search for a product")
    print("4.  Update product price")
    print("5.  Add stock")
    print("6.  Remove stock")
    print("7.  Register supplier")
    print("8.  View suppliers")
    print("9.  Record a sale")
    print("10. View sales records")
    print("11. View total revenue")
    print("0.  Exit")

    print("=" * 45)



def main():
    while True:
        display_menu()

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            add_product()

        elif choice == "2":
            view_products()

        elif choice == "3":
            search_product()

        elif choice == "4":
            update_product_price()

        elif choice == "5":
            add_stock()

        elif choice == "6":
            remove_stock()

        elif choice == "7":
            register_supplier()

        elif choice == "8":
            view_suppliers()

        elif choice == "9":
            record_sale()

        elif choice == "10":
            view_sales()

        elif choice == "11":
            view_revenue()

        elif choice == "0":
            print("\nThank you for using the Retail Store Management System!")
            break

        else:
            print("Invalid choice. Please select an option from 0 to 11.")

        input("\nPress Enter to return to the main menu...")


if __name__ == "__main__":
    main()
