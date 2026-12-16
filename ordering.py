#This file is for ordering pizza
# a list of available pizza option
pizzas = ["Margherita", "Pepperoni", "BBQ Chicken", 'Veggie Supreme', "Hawaiian"]

#creating an order. Getting pizza name and quantity as input(via while loop), check for validity against the list: pizzas (via if statement) and the while loop ends when customer enters no

def create_order():
    order = {}

#start of while loop
    while True:
        pizza = input("Enter pizza name: ").strip().title()
        if pizza not in pizzas:
            print("Invalid pizza name. Please enter a pizza from our menu.")
            continue

        quantity = int(input("Enter quantity: "))

        add_to_order(order, pizza, quantity)

        choice = input("Would you like to order another pizza? (yes/no): ")

        if choice.lower() == "no":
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