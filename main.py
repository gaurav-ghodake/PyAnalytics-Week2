
from tracker import ExpenseTracker
import storage


def show_menu():
    print("\n===== PyAnalytics Expense Tracker =====")
    print("1. View Expenses")
    print("2. Add Expense")
    print("3. Search Expense")
    print("4. Export Report")
    print("5. Exit")


def main():

    tracker = ExpenseTracker()

    rows = storage.load_data()
    tracker.load_expenses(rows)

    print("\nWelcome to PyAnalytics!")
    print("Invalid rows skipped:", tracker.skipped_rows)

    while True:

        show_menu()

        choice = input("Enter your choice: ").strip()

        if choice == "1":

            tracker.show_expenses()

        elif choice == "2":

            print("\nAdd New Expense")

            date = input("Enter date: ")
            category = input("Enter category: ")
            description = input("Enter description: ")
            amount = input("Enter amount: ")

            success = tracker.add_expense(
                date, category, description, amount
            )

            if success:
                storage.save_expense(tracker.expenses[-1])

        elif choice == "3":

            keyword = input("Enter search keyword: ")
            tracker.search_expenses(keyword)

        elif choice == "4":

            totals = tracker.category_totals()
            storage.export_report(totals)

            print("Report exported successfully!")

        elif choice == "5":

            print("Thank you for using PyAnalytics!")
            break

        else:

            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
