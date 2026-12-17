# Mamma Mia Pizzeria App
# Discounts and billing 
# Apply custom discount percentage
from order_management import *
from Menu import*
 
def get_subtotal(order):
    subtotal=0
    for item in order :
        subtotal =subtotal +item["price"] * item["quantity"]
        return subtotal

def apply_discount(total):
   discount_percent =int (input("Enter discount percentage (%): "))
   discount_amount = total * (discount_percent /100)
   final_price = total - discount_amount
   print(f"Discount applied: - €{discount_amount:.2f}")
   return final_price
#15% Seasonal Discount
def seasonal_discount(order):
   if not order:
      print("No items in the cart.")
      return 
   print("\n15% SEASONAL DISCOUNT")
   subtotal = get_subtotal()
   discount_amount = subtotal * 0.15
   final_price = subtotal - discount_amount
   print(f"Original Total: €{subtotal:.2f}")
   print(f"15% Discount: - €{discount_amount:.2f}")
   print(f"Final Total:€{final_price:.2f}")
   return final_price
#total bill calculation
def calculate_tota(order):
   print("\nFINAL BILL")
   subtotal = get_subtotal()
   print(f"Subtotal:€{subtotal:.2f}")
   want_discount = input("\nApply custom discount? (yes / no): ")
   if want_discount == "yes":
         final_price = apply_discount(subtotal)
   else:
         final_price = subtotal
         print(f"\nFINAL TOTAL:€{final_price:.2f}")
         return final_price
   