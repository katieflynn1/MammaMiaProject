# Mamma Mia's Pizzeria
# Main Application
 
# Display the main menu
from Menu import*
from order_management import*
from employee import*
from ordering import*
def main_menu():
 
    print("\n===================================")
    print("       MAMMA MIA'S PIZZERIA")
    print("===================================")
    print("1. Display Pizza Menu")
    print("2. Create Customer Order")
    print("3. Review Current Order")
    print("4. Update Order Quantity")
    print("5. Remove item from Order")
    print("6. Apply Seasonal Discount")
    print("7. Calculate Final Bill")
    print("8. Exit")
    print("===================================")
 
    choice = input("Please select an option (1-8): ")
 
    return choice
 
 
# Main application function
def main():
    current_order = {}
    while True:
 
        choice = main_menu()
 
        if choice == "1":
           display_pizza()
 
        elif choice == "2":
            current_order = create_order()
 
        elif choice == "3":
            review_order(current_order)
 
        elif choice == "4":
            update_quantity(current_order)
 
        elif choice == "5":
            remove_item(current_order)
 
        elif choice == "6":
           total = review_order(current_order)
           discounted_total = apply_discount(total)# will be replaced with functions
 
        elif choice == "7":
            print("Calculating final bill...") # will be replaced with functions
 
        elif choice == "8":
            print("\nThank you for visiting Mamma Mia's Pizzeria!")
            print("Goodbye!")
            break
 
        else:
            print("Invalid option. Please select a number between 1 and 8.")
       
        if choice != "8":
            input("\nPress Enter to return to the main menu...")
 
# Run application
if __name__ == "__main__":
    main()
