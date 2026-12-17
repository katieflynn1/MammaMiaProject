# Mamma Mia's Pizzeria
# Main Application

from Menu import*
from ordering import*
from employee import*

# Display the main menu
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

    while True:

        choice = main_menu()

        if choice == "1":
           display_pizza()

        elif choice == "2":
            create_order()

        elif choice == "3":
            print("Reviewing current order...") # will be replaced with functions

        elif choice == "4":
            print("Updating order quantity...") # will be replaced with functions

        elif choice == "5":
            print("Removing item from order...") # will be replaced with functions

        elif choice == "6":
            seasonal_discount()

        elif choice == "7":
            calculate_total()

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
