#mamma Mia Pizzeria App
pizzas = [
   {"name":"Margherita", "price":10.00, "toppings":"Cheese"},
   {"name":"Pepperoni", "price":12.00, "toppings":"Cheese, pepperoni"},
   {"name":"BBQ Chicken", "price":14.00, "toppings":"Cheese, BBQ sauce, chicken"},
   {"name":"Veggie Supreme", "price":13.00, "toppings":"Cheese, peppers, onions, corn, olives"},
   {"name":"Hawaiian", "price":12.50, "toppings":"Cheese, Pineapple, pepperoni"}
]
extra_toppings = [
   {"name":"Mushroom", "price":1.00},
   {"name":"Jalapeno", "price":1.00},
   {"name":"Extra Cheese", "price":1.50}
]


cart = []
# Discounts and billing 
# Apply custom discount percentage
def apply_discount(total):
   discount_percent = float(input("Enter discount percentage (%): "))
   discount_amount = total * (discount_percent / 100)
   final_price = total - discount_amount
   print(f"Discount applied: - €{discount_amount:.2f}")
   return final_price

def calculate_total():
   print("\nFINAL BILL")
   subtotal = 0
   for item in cart:
       subtotal = subtotal + item["price"]
   print(f"Subtotal:€{subtotal:.2f}")
   want_discount = input("\nApply discount? (yes / no): ").lower()
   if want_discount == "yes":
       final_price = apply_discount(subtotal)
   else:
       final_price = subtotal
   print(f"\nFINAL TOTAL:€{final_price:.2f}")
   return final_price