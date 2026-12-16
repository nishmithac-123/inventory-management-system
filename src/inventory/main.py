from .product import Product
from .electronic_product import ElectronicProduct
from .clothing_product import ClothingProduct
from .inventory_manager import InventoryManager
from .storage import InventoryStorage
from .exceptions import InventoryError


def main():
    inventory = InventoryManager()
    storage = InventoryStorage()

    while True:
        print("\n===== INVENTORY MANAGEMENT SYSTEM =====")
        print("1. Add Product")
        print("2. View Products")
        print("3. Remove Product")
        print("4. Update Stock")
        print("5. Sell Product")
        print("6. Save as JSON")
        print("7. Save as CSV")
        print("8. Load JSON")
        print("9. Load CSV")
        print("10. Exit")

        choice = input("Enter your choice: ")

        try:
            if choice == "1":
                print("\n1. General Product")
                print("2. Electronic Product")
                print("3. Clothing Product")

                product_type = input("Select product type: ")

                product_id = input("Enter product ID: ")
                name = input("Enter product name: ")
                price = float(input("Enter product price: "))
                quantity = int(input("Enter quantity: "))

                if product_type == "2":
                    warranty = int(input("Enter warranty years: "))
                    product = ElectronicProduct(
                        product_id, name, price, quantity, warranty
                    )

                elif product_type == "3":
                    size = input("Enter clothing size: ")
                    product = ClothingProduct(
                        product_id, name, price, quantity, size
                    )

                elif product_type == "1":
                    product = Product(product_id, name, price, quantity)

                else:
                    print("Invalid product type.")
                    continue

                inventory.add_product(product)
                print("Product added successfully!")

            elif choice == "2":
                products = inventory.view_products()

                if not products:
                    print("No products available.")
                else:
                    for product in products:
                        print(product.display_details())

            elif choice == "3":
                product_id = input("Enter product ID: ")
                inventory.remove_product(product_id)
                print("Product removed successfully!")

            elif choice == "4":
                product_id = input("Enter product ID: ")
                quantity = int(input("Enter new quantity: "))
                inventory.update_stock(product_id, quantity)
                print("Stock updated successfully!")

            elif choice == "5":
                product_id = input("Enter product ID: ")
                quantity = int(input("Enter selling quantity: "))
                inventory.sell_product(product_id, quantity)
                print("Product sold successfully!")

            elif choice == "6":
                storage.save_json(
                    inventory.view_products(),
                    "data/inventory.json"
                )
                print("Inventory saved as JSON.")

            elif choice == "7":
                storage.save_csv(
                    inventory.view_products(),
                    "data/inventory.csv"
                )
                print("Inventory saved as CSV.")

            elif choice == "8":
                print(storage.load_json("data/inventory.json"))

            elif choice == "9":
                print(storage.load_csv("data/inventory.csv"))

            elif choice == "10":
                print("Thank you for using Inventory Management System!")
                break

            else:
                print("Invalid menu choice.")

        except InventoryError as error:
            print("Inventory Error:", error)

        except (ValueError, OSError) as error:
            print("Error:", error)


if __name__ == "__main__":
    main()