#This file is for ordering pizza
#importing from the file Menu.py
from Menu import *

#creating an order. Getting pizza name and quantity as input(via while loop), check for validity against the list: pizzas (via if statement) and the while loop ends when customer enters no

def create_order():
    order = {}
    display_pizza()

#start of while loop
    while True:
        pizza_number = input("Enter pizza number (1-5): ")
        if not pizza_number.isdigit():
            print("Invalid input. Please enter a number.")
            continue
        pizza_number = int(pizza_number)
        if pizza_number not in pizza:
            print("Pizza not available. Please choose from the menu.")
            continue

        quantity = (input("Enter quantity: "))
        if not quantity.isdigit() or int(quantity) <= 0:
            print("Please enter a valid quantity.")
            continue

        quantity = int(quantity)
        pizza_name = pizza[pizza_number]["Name"]

        add_to_order(order, pizza_name, quantity)

        choice = input("Would you like to order another pizza? (yes/no): ").strip().lower()

        if choice == "no":
            break

    print("Your order has been created successfully!")
    return order

# adding the pizza and quantity returned by while loop to the dictionary order
def add_to_order(order, pizza, quantity):
    order[pizza] = order.get(pizza, 0) + quantity
    print(quantity, pizza, " pizza added to your order")


if __name__ == "__main__":
    customer_order = create_order()

#printing the final order output
    for pizza, quantity in customer_order.items():
        print(quantity, "x", pizza)