import csv
import os
from datetime import datetime
from collections import defaultdict

FILE_NAME = "expenses.csv"


# Create CSV file if it does not exist
def create_file():
    if not os.path.exists(FILE_NAME):
        with open(FILE_NAME, "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["Date", "Category", "Description", "Amount"])


# Add a new expense
def add_expense():
    print("\n--- ADD EXPENSE ---")

    date = input("Enter date (YYYY-MM-DD): ")

    try:
        datetime.strptime(date, "%Y-%m-%d")
    except ValueError:
        print("Invalid date format!")
        return

    category = input("Enter category: ")
    description = input("Enter description: ")

    try:
        amount = float(input("Enter amount: "))

        if amount <= 0:
            print("Amount must be greater than zero!")
            return

    except ValueError:
        print("Please enter a valid amount!")
        return

    with open(FILE_NAME, "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([date, category, description, amount])

    print("Expense added successfully!")


# View all expenses
def view_expenses():
    print("\n--- ALL EXPENSES ---")

    with open(FILE_NAME, "r") as file:
        reader = csv.DictReader(file)

        found = False

        for row in reader:
            found = True
            print(
                f"Date: {row['Date']} | "
                f"Category: {row['Category']} | "
                f"Description: {row['Description']} | "
                f"Amount: Rs.{float(row['Amount']):.2f}"
            )

        if not found:
            print("No expenses recorded yet.")


# Filter expenses by category
def filter_expenses():
    print("\n--- FILTER EXPENSES ---")

    search_category = input("Enter category to search: ").strip()

    found = False

    with open(FILE_NAME, "r") as file:
        reader = csv.DictReader(file)

        for row in reader:
            if row["Category"].lower() == search_category.lower():
                found = True
                print(row)

    if not found:
        print("No expenses found in this category.")


# Filter expenses by date
def filter_by_date():
    print("\n--- FILTER BY DATE ---")

    search_date = input("Enter date (YYYY-MM-DD): ")

    found = False

    with open(FILE_NAME, "r") as file:
        reader = csv.DictReader(file)

        for row in reader:
            if row["Date"] == search_date:
                found = True
                print(row)

    if not found:
        print("No expenses found on this date.")


# Display category-wise summary
def category_summary():
    print("\n--- CATEGORY SUMMARY ---")

    category_totals = defaultdict(float)
    total = 0

    with open(FILE_NAME, "r") as file:
        reader = csv.DictReader(file)

        for row in reader:
            amount = float(row["Amount"])
            category_totals[row["Category"]] += amount
            total += amount

    if not category_totals:
        print("No expenses available.")
        return

    for category, amount in category_totals.items():
        print(f"{category}: Rs.{amount:.2f}")

    print("-----------------------")
    print(f"Total Expenses: Rs.{total:.2f}")


# Main menu
def main():
    create_file()

    while True:

        print("\n================================")
        print("     PERSONAL EXPENSE TRACKER")
        print("================================")

        print("1. Add Expense")
        print("2. View All Expenses")
        print("3. Filter by Category")
        print("4. Filter by Date")
        print("5. Category Summary")
        print("6. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            add_expense()

        elif choice == "2":
            view_expenses()

        elif choice == "3":
            filter_expenses()

        elif choice == "4":
            filter_by_date()

        elif choice == "5":
            category_summary()

        elif choice == "6":
            print("Thank you for using Expense Tracker!")
            break

        else:
            print("Invalid choice! Please try again.")


# Run the program
if __name__ == "__main__":
    main()