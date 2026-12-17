# Mamma Mia's Pizzeria
# Main Application

# Display the main menu
from Menu import*
def main_menu():

    print("\n===================================")
    print("       MAMMA MIA'S PIZZERIA")
    print("===================================")
    print("1. Display Pizza Menu")
    print("2. View Pizza Details")
    print("3. Create Customer Order")
    print("4. Review Current Order")
    print("5. Update Order Quantity")
    print("6. Remove item from Order")
    print("7. Apply Seasonal Discount")
    print("8. Calculate Final Bill")
    print("9. Exit")
    print("===================================")

    choice = input("Please select an option (1-9): ")

    return choice


# Main application function
def main():

    while True:

        choice = main_menu()

        if choice == "1":
           display_pizza()

        elif choice == "2":
            print("Displaying pizza details...") # will be replaced with functions

        elif choice == "3":
            print("Creating customer order...") # will be replaced with functions

        elif choice == "4":
            print("Reviewing current order...") # will be replaced with functions

        elif choice == "5":
            print("Updating order quantity...") # will be replaced with functions

        elif choice == "6":
            print("Removing item from order...") # will be replaced with functions

        elif choice == "7":
            print("Applying Seasonal discount...") # will be replaced with functions

        elif choice == "8":
            print("Calculating final bill...") # will be replaced with functions

        elif choice == "9":
            print("\nThank you for visiting Mamma Mia's Pizzeria!")
            print("Goodbye!")
            break

        else:
            print("Invalid option. Please select a number between 1 and 9.")
        
        if choice != "9":
            input("\nPress Enter to return to the main menu...")

# Run application
if __name_
_ == "__main__":
    main()
