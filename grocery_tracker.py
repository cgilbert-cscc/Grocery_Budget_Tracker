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

        # Collect grocery item information.
        name = input("\nEnter grocery item name: ")
        price = float(input("Enter item price: $"))
        quantity = int(input("Enter quantity: "))

        # Store the grocery item in a dictionary.
        item = {
            "name": name,
            "price": price,
            "quantity": quantity
        }

        # Add the dictionary to the grocery list.
        grocery_list.append(item)

        print(f"\n{name} added successfully!")

    elif choice == "2":

        if not grocery_list:
            print("\nYour shopping list is empty.")

        else:
            print("\n========== SHOPPING LIST ==========")

            for number, item in enumerate(grocery_list, start=1):
                print(f"\n{number}. {item['name']}")
                print(f"   Price: ${item['price']:.2f}")
                print(f"   Quantity: {item['quantity']}")

            print(f"\nTotal number of entries: {len(grocery_list)}")

    elif choice == "3":

        total = 0.0

        for item in grocery_list:
            item_total = item["price"] * item["quantity"]
            total += item_total

        total = round(total, 2)
        remaining = round(budget - total, 2)

        print("\n========== BUDGET SUMMARY ==========")
        print(f"Your budget:       ${budget:.2f}")
        print(f"Grocery total:     ${total:.2f}")
        print(f"Remaining budget:  ${remaining:.2f}")

        if remaining > 0:
            print("\nYou are within your budget!")

        elif remaining == 0:
            print("\nYou have reached your exact budget!")

        else:
            print(f"\nWarning! You are over budget by ${abs(remaining):.2f}.")

        elif choice == "4":

        if not grocery_list:
            print("\nYour shopping list is empty.")

        else:
            print("\n========== REMOVE ITEM ==========")

            for number, item in enumerate(grocery_list, start=1):
                print(f"{number}. {item['name']}")

    elif choice == "5":
        print("\nThank you for using Grocery Budget Tracker!")
        break

    else:
        print("\nInvalid choice. Please select 1 through 5.")