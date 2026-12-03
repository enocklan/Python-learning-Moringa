PizzaSize = str(input("Enter the size of the pizza (small, large): "))
NumberOfToppings = int(input("Enter the number of toppings: "))
DeliveryDistance = float(input("Enter the delivery distance in miles: "))

if PizzaSize == "small":
    BasePrice = 8
elif PizzaSize == "large":
    BasePrice = 12
else:
    print("Invalid pizza size. Please enter 'small' or 'large'.")
    exit()

ToppingsCost = NumberOfToppings * 1

DeliveryFee = 0

if DeliveryDistance == 0:
    DeliveryFee = 0
elif DeliveryDistance <= 5:
    DeliveryFee = 2
else:
    DeliveryFee = 2 + (DeliveryDistance - 5)

TotalCost = BasePrice + ToppingsCost + DeliveryFee

print("\n========== PIZZA ORDER SUMMARY ==========")

print(f"Pizza Size: {PizzaSize.capitalize()}")
print(f"Base Price: ${BasePrice:.2f}")
print(f"Number of Toppings: {NumberOfToppings}")
print(f"Toppings Cost: ${ToppingsCost:.2f}")
print(f"Delivery Fee: ${DeliveryFee:.2f}")

print("----------------------------------------")

print(f"Total Order Cost: ${TotalCost:.2f}")

print("========================================")
