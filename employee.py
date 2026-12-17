#Mamma Mia Pizzeria App
# Discounts and billing
# Apply custom discount percentage
from order_management import *
from Menu import*


def get_subtotal(order):
    subtotal = 0

    for pizza_name, quantity in order.items():
        for item in pizza.values():
            if item["Name"].strip() == pizza_name.strip():
                subtotal += item["price"] * quantity
                break

    return subtotal

def apply_discount(total):
   discount_percent =float (input("Enter discount percentage (%): "))
   discount_amount = total * (discount_percent /100)
   final_price = total - discount_amount
   print(f"Discount applied: - €{discount_amount:.2f}")
   return final_price


def calculate_total(order):
    if not order:
        print("Your order is empty.")
        return 0

    print("\nFINAL BILL")

    subtotal = get_subtotal(order)

    print(f"\nFINAL TOTAL: €{subtotal:.2f}")
    return subtotal

 