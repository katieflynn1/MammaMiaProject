pizza = {
    1: {"Name": "Margherita  ", "price": 10.00,"Toppings":"Cheese","size":"small,medium,large"},
    2: {"Name": "Pepperoni ", "price": 12.00 ,"Toppings":"Cheese,pepperoni","size":"small,medium,large"},
    3: {"Name": "BBQ Chicken ", "price":14.00,"Toppings":"Cheese,BBQ sauce,chicken","size":"small,medium,large"},
    4: {"Name": "Veggie Supreme ", "price": 13.00,"Toppings":"Cheese,peppers,onions,corn,olives","size":"small,medium,large"},
    5: {"Name": "Hawaiian ", "price": 12.50,"Toppings":"Cheese,pineapple,pepperoni","size":"small,medium,large"}
}

def display_pizza():
 print("\n========================================== Pizzas ========================================")
 print("No.     Pizzas                Price    Toppings                           Size")
 for number,  items in pizza.items ():
  print(f"{number:<8}{items["Name"]:<22}€{items["price"]:.2f}    {items["Toppings"]:34}{items["size"]:30}")
 print("============================================================================================")

 
