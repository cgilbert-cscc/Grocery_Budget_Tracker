"""
Program: Grocery Shopping List and Budget Tracker
Author: Claude-henri
Purpose: Help users manage their grocery shopping list and budget effectively.
Resources: Python 3.11, Visual Studio Code, Python Crash Course
Date: November 22, 2026
"""


def get_budget():
    """Collect and return the user's grocery budget."""
    while True:
        budget_input = input("\nEnter your grocery budget: $").strip()

        if budget_input.replace(".", "", 1).isdecimal():
            budget = float(budget_input)
            return budget

        else:
            print("Invalid input. Please enter a non-negative number.")


def display_menu():
    """Display the main menu options."""
    print("\n========== MAIN MENU ==========")
    print("1. Add grocery item")
    print("2. View shopping list")
    print("3. View total and remaining budget")
    print("4. Remove grocery item")
    print("5. Exit")


def add_item(grocery_list):
    """Collect grocery item information and add it to the list."""
    name = input("\nEnter grocery item name: ").strip()

    if not name:
        print("Item name cannot be empty.")
        return

    price_input = input("Enter item price: $").strip()

    if price_input.replace(".", "", 1).isdecimal():
        price = float(price_input)

    else:
        print("Invalid price. Please enter a non-negative number.")
        return

    quantity_input = input("Enter quantity: ").strip()

    if quantity_input.isdecimal():
        quantity = int(quantity_input)

        if quantity <= 0:
            print("Quantity must be greater than zero.")
            return

    else:
        print("Invalid quantity. Please enter a whole number.")
        return

    item = {
        "name": name,
        "price": price,
        "quantity": quantity
    }

    grocery_list.append(item)

    print(f"\n{name} added successfully!")


def view_list(grocery_list):
    """Display the numbered grocery shopping list."""
    if not grocery_list:
        print("\nYour shopping list is empty.")

    else:
        print("\n========== SHOPPING LIST ==========")

        for number, item in enumerate(grocery_list, start=1):
            print(f"\n{number}. {item['name']}")
            print(f"   Price: ${item['price']:.2f}")
            print(f"   Quantity: {item['quantity']}")

        print(f"\nTotal number of entries: {len(grocery_list)}")


def calculate_total(grocery_list):
    """Calculate and return the total grocery cost."""
    total = 0.0

    for item in grocery_list:
        item_total = item["price"] * item["quantity"]
        total += item_total

    total = round(total, 2)

    return total


def view_budget(grocery_list, budget):
    """Display the grocery total and remaining budget."""
    total = calculate_total(grocery_list)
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


def remove_item(grocery_list):
    """Remove a grocery item using its displayed number."""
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


def main():
    """Run the Grocery Shopping List and Budget Tracker."""
    print("     GROCERY BUDGET TRACKER")

    print("\nWelcome to your Grocery Budget Tracker!")

    budget = get_budget()

    print(f"\nYour budget is: ${budget:.2f}")

    grocery_list = []

    while True:
        display_menu()

        choice = input("\nChoose an option (1-5): ").strip()

        if choice == "1":
            add_item(grocery_list)

        elif choice == "2":
            view_list(grocery_list)

        elif choice == "3":
            view_budget(grocery_list, budget)

        elif choice == "4":
            remove_item(grocery_list)

        elif choice == "5":
            print("\nThank you for using Grocery Budget Tracker!")
            break

        else:
            print("\nInvalid choice. Please select 1 through 5.")


main()