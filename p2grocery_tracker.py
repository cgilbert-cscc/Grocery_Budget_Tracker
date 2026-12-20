"""
Program: Grocery Shopping List and Budget Tracker
Author: Claude-henri
Purpose: Help users manage their grocery shopping list and budget effectively.
Resources: Python 3.11, Visual Studio Code, Python Crash Course
Date: November 22, 2026
"""


class GroceryItem:
    """Represent an individual grocery item."""

    def __init__(self, name, price, quantity):
        """Initialize the grocery item's attributes."""
        self.name = name
        self.price = price
        self.quantity = quantity

    def calculate_cost(self):
        """Calculate and return the grocery item's total cost."""
        return self.price * self.quantity


class ShoppingList:
    """Manage grocery items and budget calculations."""

    def __init__(self, budget):
        """Initialize the budget and an empty grocery list."""
        self.budget = budget
        self.items = []

    def add_item(self, item):
        """Add a grocery item to the shopping list."""
        self.items.append(item)

    def remove_item(self, index):
        """Remove and return a grocery item."""
        return self.items.pop(index)

    def calculate_total(self):
        """Calculate and return the total grocery cost."""
        total = 0.0

        for item in self.items:
            total += item.calculate_cost()

        return round(total, 2)

    def calculate_remaining(self):
        """Calculate and return the remaining budget."""
        return round(self.budget - self.calculate_total(), 2)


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


def add_item(shopping_list):
    """Collect grocery information and create a grocery item."""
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

    item = GroceryItem(name, price, quantity)

    shopping_list.add_item(item)

    print(f"\n{name} added successfully!")


def view_list(shopping_list):
    """Display the numbered grocery shopping list."""
    if not shopping_list.items:
        print("\nYour shopping list is empty.")

    else:
        print("\n========== SHOPPING LIST ==========")

        for number, item in enumerate(shopping_list.items, start=1):
            print(f"\n{number}. {item.name}")
            print(f"   Price: ${item.price:.2f}")
            print(f"   Quantity: {item.quantity}")

        print(f"\nTotal number of entries: {len(shopping_list.items)}")


def view_budget(shopping_list):
    """Display the grocery total and remaining budget."""
    total = shopping_list.calculate_total()
    remaining = shopping_list.calculate_remaining()

    print("\n========== BUDGET SUMMARY ==========")
    print(f"Your budget:       ${shopping_list.budget:.2f}")
    print(f"Grocery total:     ${total:.2f}")
    print(f"Remaining budget:  ${remaining:.2f}")

    if remaining > 0:
        print("\nYou are within your budget!")

    elif remaining == 0:
        print("\nYou have reached your exact budget!")

    else:
        print(f"\nWarning! You are over budget by ${abs(remaining):.2f}.")


def remove_item(shopping_list):
    """Remove a grocery item using its displayed number."""
    if not shopping_list.items:
        print("\nYour shopping list is empty.")

    else:
        print("\n========== REMOVE ITEM ==========")

        for number, item in enumerate(shopping_list.items, start=1):
            print(f"{number}. {item.name}")

        remove_input = input("\nEnter the item number to remove: ").strip()

        if remove_input.isdecimal():
            remove_number = int(remove_input)

            if 1 <= remove_number <= len(shopping_list.items):

                # Convert the displayed number to a list index.
                removed_item = shopping_list.remove_item(remove_number - 1)

                print(f"\n{removed_item.name} has been removed successfully!")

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

    shopping_list = ShoppingList(budget)

    while True:
        display_menu()

        choice = input("\nChoose an option (1-5): ").strip()

        if choice == "1":
            add_item(shopping_list)

        elif choice == "2":
            view_list(shopping_list)

        elif choice == "3":
            view_budget(shopping_list)

        elif choice == "4":
            remove_item(shopping_list)

        elif choice == "5":
            print("\nThank you for using Grocery Budget Tracker!")
            break

        else:
            print("\nInvalid choice. Please select 1 through 5.")


main()