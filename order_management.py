# Order Management
# Review orders
# Update orders
# Remove orders

from ordering import*
from Menu import*
# ordering file returns the dictonary order with values eg: {"Margherita": 2, "Pepperoni": 3} 
def review_order(order):
    if not order:
        print("No items in the order.")
        return

    print("\n----- Current Order -----")
    total = 0

    for pizza_name, quantity in order.items():
        for item in pizza.values():
            if item["Name"].strip() == pizza_name.strip():
                subtotal = item["price"] * quantity
                total += subtotal
                print(f"{pizza_name} x {quantity} = €{subtotal:.2f}")



    print(f"\nCurrent Total: €{total:.2f}")
    return total


def update_quantity(order):
    if not order:
        print("No items in the order.")
        return

    print("\n----- Current Order -----")
    for number, item in pizza.items():
        if item["Name"] in order:
            print(number, "-", item["Name"], "x", order[item["Name"]])

    pizza_number = input("Enter pizza number to update: ")
    if not pizza_number.isdigit() or int(pizza_number) not in pizza:
        print("Invalid pizza number.")
        return

    pizza_name = pizza[int(pizza_number)]["Name"]
    if pizza_name not in order:
        print("This pizza is not in your order.")
        return

    quantity = input("Enter new quantity: ")
    if not quantity.isdigit() or int(quantity) <= 0:
        print("Invalid quantity.")
        return

    order[pizza_name] = int(quantity)
    print(pizza_name, "quantity updated to", quantity)

def remove_item(order):

    if not order:

        print("Your order is currently empty.")

        return
    print("\n----- Remove Item From Order -----")
    for number, item in pizza.items():

        if item["Name"] in order:

            print(number, "-", item["Name"], "x", order[item["Name"]])
    pizza_number = input("Enter pizza number to remove: ")
    if not pizza_number.isdigit() or int(pizza_number) not in pizza:

        print("Invalid pizza number.")

        return
    pizza_name = pizza[int(pizza_number)]["Name"]
    if pizza_name in order:

        del order[pizza_name]

        print(pizza_name, "removed from your order.")

    else:

        print("This pizza is not in your order.")
 