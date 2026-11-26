"""
Program: Grocery Shopping List and Budget Tracker
Author: Claude-henri
Purpose: Help users manage their grocery shopping list and budget effectively.
Date: November 22, 2026
"""

print("     GROCERY BUDGET TRACKER")

print("\nWelcome to your Grocery Budget Tracker!")

# Ask the user to enter their budget.
budget = float(input("\nEnter your grocery budget: $"))

print(f"\nYour budget is: ${budget:.2f}")

grocery_list = []

while True:
    print("\n========== MAIN MENU ==========")
    print("1. Add grocery item")
    print("2. View shopping list")
    print("3. View total and remaining budget")
    print("4. Remove grocery item")
    print("5. Exit")

    choice = input("\nChoose an option (1-5): ")

    if choice == "1":

        # collect grocery item information.
        name = input("\nEnter grocery item name: ")
        price = float(input("Enter item price: $"))
        quantity = int(input("Enter quantity: "))

        item = {
            "name": name,
            "price": price,
            "quantity": quantity
        }

        # add the dictionary to the grocery list.
        grocery_list.append(item)

        print(f"\n{name} added successfully!")

    elif choice == "2":
        print("\nYour grocery list:")
        print(grocery_list)

    elif choice == "3":
        print("\nYou selected: View total and remaining budget")

    elif choice == "4":
        print("\nYou selected: Remove grocery item")

    elif choice == "5":
        print("\nThank you for using Grocery Budget Tracker!")
        break

    else:
        print("\nInvalid choice. Please select 1 through 5.")
