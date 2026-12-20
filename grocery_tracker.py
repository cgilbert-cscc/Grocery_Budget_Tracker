"""
Program: Grocery Shopping List and Budget Tracker
Author: Claude-henri
Purpose: Help users manage their grocery shopping list and budget effectively.
Resources: Python 3.11, Visual Studio Code, Python Crash Course
Date: November 22, 2026
"""

print("     GROCERY BUDGET TRACKER")

print("\nWelcome to your Grocery Budget Tracker!")

while True:
    budget_input = input("\nEnter your grocery budget: $").strip()

    if budget_input.replace(".", "", 1).isdecimal():
        budget = float(budget_input)
        break

    else:
        print("Invalid input. Please enter a non-negative number.")

print(f"\nYour budget is: ${budget:.2f}")

grocery_list = []

while True:
    print("\n========== MAIN MENU ==========")
    print("1. Add grocery item")
    print("2. View shopping list")
    print("3. View total and remaining budget")
    print("4. Remove grocery item")
    print("5. Exit")

    choice = input("\nChoose an option (1-5): ").strip()

    if choice == "1":

        name = input("\nEnter grocery item name: ").strip()

        if not name:
            print("Item name cannot be empty.")
            continue

        price_input = input("Enter item price: $").strip()

        if price_input.replace(".", "", 1).isdecimal():
            price = float(price_input)

        else:
            print("Invalid price. Please enter a non-negative number.")
            continue

        quantity_input = input("Enter quantity: ").strip()

        if quantity_input.isdecimal():
            quantity = int(quantity_input)

            if quantity <= 0:
                print("Quantity must be greater than zero.")
                continue

        else:
            print("Invalid quantity. Please enter a whole number.")
            continue

        item = {
            "name": name,
            "price": price,
            "quantity": quantity
        }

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

            remove_input = input("\nEnter the item number to remove: ").strip()

            if remove_input.isdecimal():
                remove_number = int(remove_input)

                if 1 <= remove_number <= len(grocery_list):

                    # Convert the displayed number to a list index.
                    removed_item = grocery_list.pop(remove_number - 1)

                    print(f"\n{removed_item['name']} has been removed successfully!")

                else:
                    print("\nInvalid item number.")

            else:
                print("\nInvalid input. Please enter a whole number.")

    elif choice == "5":
        print("\nThank you for using Grocery Budget Tracker!")
        break

    else:
        print("\nInvalid choice. Please select 1 through 5.")