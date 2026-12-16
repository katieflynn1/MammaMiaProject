Pizzas = {
    1: {"Name": "Margherita  ", "price": 10.00,"Toppings": "Cheese","size":"small,medium,large"},
    2: {"Name": "Pepperoni ", "price": 12.00 ,"Toppings": "Cheese,pepperoni","size":"small,medium,large"},
    3: {"Name": "BBQ Chicken ", "price":14.00,"Toppings": "Cheese, BBQ sauce, chicken ","size":"small,medium,large"},
    4: {"Name": "Fish & Chips", "price": 13.00,"Toppings": "Cheese, peppers, onions, corn, olives ","size":"small,medium,large"},
    5: {"Name": "Soft Drink", "price": 12.50,"Toppings": "Cheese, Pineapple, pepperoni ","size":"small,medium,large"}
}

def display_pizza():
 print("\n========== Pizzas ==========")
 print("No.     Pizzas                  Price  Toppings               Size          ")
 for number,  pizza in Pizzas.pizza():
  print(F"{number},{name}€{price}{Toppings}{size}")