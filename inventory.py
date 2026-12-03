import json
import logging

logging.basicConfig(
    filename="inventory.log",
    level=logging.INFO,
    format="%(asctime)s - %(message)s - %(levelname)s",
)

inventory = {}
# store inventory products inside inventory json file

try:
    with open("inventory.json", "r") as file:
        inventory = json.load(file)
    logging.info("Inventory file loaded successfully")
except FileNotFoundError:
    print("Inventory file not found!")
    logging.info("Inventory file does not exist")
except json.JSONDecodeError:
    print("Inventory file is empty or contains invalid json!")
    logging.error("Inventory file is empty or contains invalid json!")

name = input("Enter your product name: ")
try:
    quantity = int(input("Enter the product quantity: "))
    price = float(input("Enter the product price: "))

    if name not in inventory:
        inventory[name] = {"quantity": quantity, "price": price}
        print(f"Product {name} added successfully")
        logging.info(f"Product {name} added successfully")
        with open("inventory.json", "w") as file:
            json.dump(inventory, file, indent=4)
        logging.info("Inventory saved successfully!")
    else:
        print(f"Product {name} already exists!")
        logging.info(f"Product {name} already exists!")

except ValueError:
    print("Product quantity must be an integer and price must be a number!")
    logging.error(
        "Product quantity must be an integer and price must be a number!"
    )

print(inventory)