import logging
import json

logging.basicConfig(
    filename = "inventory.log",
    level = logging.INFO,
    format = "%(asctime)s -%(message)s - %(levelname)s"
)

inventory = {}
#store inventory products inside inventory json file

try:
    with open["inventory.json", "r"] as file:
        inventory = json.load(file)
    logging.INFO("inventory file loaded successfully")
except FileNotFoundError:
    print("Inventory file not found!")
    logging.INFO ("Inventory file does not exist")

except json.JSONDecodeError:
    print("Inventory file is empty or contains invalid json!")
    logging.error("Inventory file is empty or contains invalid json!")
#def add_product(inventory, name, quantity, price):
 #   if name not in inventory:
       # inventory[name] = {
   #         "quantity": quantity,
   #         "price": price
        
      #  print(f"Product {name} added successfully")
   # else:
   #     print(f"Product {name} already exist!")

#add_product(inventory, "Rice", 5, 999.00)
#add_product(inventory, "Beans", 3, 699.00)
# add duplicate entry for rice
#add_product(inventory, "Rice", 5, 999.00)

#print(inventory)

name = str(input("Enter your product name:"))
try:
    quantity = int(input("Enter the product quantity:"))
    price = float(input("Enter the product price:"))

    if name not in inventory:
        inventory[name] = {
            "quantity": quantity,
            "price": price
        }
        print(f"Product {name} added successfully")
        logging.info(f"Product {name} added successfully")
        with open("inventory.json", "w") as file:
            json.dump(inventory, file, indent=4)
        logging.info("Inventory saved successfully!")
    else:
        print(f"Product {name} already exist!")
        logging.info(f"Product {name} already exist!")
        
except ValueError:
    print("Product price  and quantity  should be an interger ")