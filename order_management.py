
# Order Management
# Review orders
# Update orders
# Remove orders

from unicodedata import name


menu = {
    1: {"Name": "Margherita", "price": 10.00, "Toppings": "Cheese", "size": "small,medium,large"},
    2: {"Name": "Pepperoni", "price": 12.00, "Toppings": "Cheese,pepperoni", "size": "small,medium,large"},
    3: {"Name": "BBQ Chicken", "price": 14.00, "Toppings": "Cheese, BBQ sauce, chicken", "size": "small,medium,large"},
    4: {"Name": "Fish & Chips", "price": 13.00, "Toppings": "Cheese, peppers, onions, corn, olives", "size": "small,medium,large"},
    5: {"Name": "Soft Drink", "price": 12.50, "Toppings": "Cheese, Pineapple, pepperoni", "size": "small,medium,large"},
}

order = {food: quantity}
food = {name}
menu = {item_id: {"Name": item["name"], "price": item["price"], "Toppings": item["toppings"], "size": item["size"]} for item_id, item in enumerate(pizzas, start=1)}
def review_order(order, menu):
    if not order:
        print("No items in the order.")
        return

    print("\n----- Current Order -----")
    total = 0

    for item_id, quantity in order.items():
        pizza = menu[item_id]
        subtotal = pizza["price"] * quantity
        total += subtotal
        print(f"{pizza['Name']} x {quantity} = €{subtotal:.2f}")

    print(f"\nCurrent Total: €{total:.2f}")


def update_quantity(order, menu):
    try:
        item_id = int(input("Enter menu item number to update: "))
    except ValueError:
        print("Please enter a valid number.")
        return

    if item_id not in order:
        print("Item not found in order.")
        return

    try:
        new_quantity = int(input("Enter new quantity: "))
    except ValueError:
        print("Please enter a valid number.")
        return

    if new_quantity > 0:
        order[item_id] = new_quantity
        print(f"{menu[item_id]['Name']} updated to quantity {new_quantity}")
    else:
        print("Quantity must be greater than 0.")
# Order Management
# Review orders
# Update orders
# Remove orders

from unicodedata import name


menu = {
    1: {"Name": "Margherita", "price": 10.00, "Toppings": "Cheese", "size": "small,medium,large"},
    2: {"Name": "Pepperoni", "price": 12.00, "Toppings": "Cheese,pepperoni", "size": "small,medium,large"},
    3: {"Name": "BBQ Chicken", "price": 14.00, "Toppings": "Cheese, BBQ sauce, chicken", "size": "small,medium,large"},
    4: {"Name": "Fish & Chips", "price": 13.00, "Toppings": "Cheese, peppers, onions, corn, olives", "size": "small,medium,large"},
    5: {"Name": "Soft Drink", "price": 12.50, "Toppings": "Cheese, Pineapple, pepperoni", "size": "small,medium,large"},
}

order = {food: quantity}
food = {name}
menu = {item_id: {"Name": item["name"], "price": item["price"], "Toppings": item["toppings"], "size": item["size"]} for item_id, item in enumerate(pizzas, start=1)}
def review_order(order, menu):
    if not order:
        print("No items in the order.")
        return

    print("\n----- Current Order -----")
    total = 0

    for item_id, quantity in order.items():
        pizza = menu[item_id]
        subtotal = pizza["price"] * quantity
        total += subtotal
        print(f"{pizza['Name']} x {quantity} = €{subtotal:.2f}")

    print(f"\nCurrent Total: €{total:.2f}")


def update_quantity(order, menu):
    try:
        item_id = int(input("Enter menu item number to update: "))
    except ValueError:
        print("Please enter a valid number.")
        return

    if item_id not in order:
        print("Item not found in order.")
        return

    try:
        new_quantity = int(input("Enter new quantity: "))
    except ValueError:
        print("Please enter a valid number.")
        return

    if new_quantity > 0:
        order[item_id] = new_quantity
        print(f"{menu[item_id]['Name']} updated to quantity {new_quantity}")
    else:
        print("Quantity must be greater than 0.")
