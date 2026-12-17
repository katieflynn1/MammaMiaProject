# Mamma Mia Pizzeria App

cart = []

# Discounts and billing 
# Apply custom discount percentage
def apply_discount(total):
   discount_percent = float(input("Enter discount percentage (%): "))
   discount_amount = total * (discount_percent /100)
   final_price = total - discount_amount
   print(f"Discount applied: - €{discount_amount:.2f}")
   return final_price

#15% Seasonal Discount
def seasonal_discount():
   if not cart:
      print("No items in the cart.")
      return 0
   print("\n15% SEASONAL DISCOUNT")
   subtotal = 0
   for item in cart:
      subtotal = subtotal + item["price"]
   discount_amount = subtotal * 0.15
   final_price = subtotal - discount_amount
   print(f"Original Total: €{subtotal:.2f}")
   print(f"15% Discount: - €{discount_amount:.2f}")
   print(f"Final Total:€{final_price:.2f}")
   return final_price

#total bill calculation
def calculate_total():
   print("\nFINAL BILL")
   subtotal = 0
   for item in cart:
      subtotal = subtotal + item["price"]
      print(f"Subtotal:€{subtotal:.2f}")
      want_discount = input("\nApply custom discount? (yes / no): ")
      if want_discount == "yes":
         final_price = apply_discount(subtotal)
      else:
         final_price = subtotal
         print(f"\nFINAL TOTAL:€{final_price:.2f}")
         return final_price
   