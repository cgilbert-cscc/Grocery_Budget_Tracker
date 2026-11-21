"""
Program: Grocery Shopping List and Budget Tracker
Author: Your Name
Purpose:
Date: November 22, 2026
"""

print("     GROCERY BUDGET TRACKER")

print("\nWelcome to your Grocery Budget Tracker!")

budget = float(input("\nEnter your grocery budget: $"))

print("\nYour budget is: $", format(budget, ".2f"))

print("\n========== MAIN MENU ==========")
print("1. Add grocery item")
print("2. View shopping list")
print("3. View total and remaining budget")
print("4. Remove grocery item")
print("5. Exit")

choice = input("\nChoose an option (1-5): ")

if choice == "1":
    print("\nYou selected: Add grocery item")

elif choice == "2":
    print("\nYou selected: View shopping list")

elif choice == "3":
    print("\nYou selected: View total and remaining budget")

elif choice == "4":
    print("\nYou selected: Remove grocery item")

elif choice == "5":
    print("\nThank you for using Grocery Budget Tracker!")

else:
    print("\nInvalid choice. Please select 1 through 5.")
