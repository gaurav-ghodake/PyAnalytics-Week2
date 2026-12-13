
class Expense:

    def __init__(self, date, category, description, amount):
        self.date = date.strip()
        self.category = category.strip().title()
        self.description = description.strip()
        self.amount = float(amount)

    def __str__(self):
        return (
            f"{self.date} | {self.category} | "
            f"{self.description} | Rs. {self.amount:.2f}"
        )


class ExpenseTracker:

    def __init__(self):
        self.expenses = []
        self.skipped_rows = 0

    def load_expenses(self, rows):
        self.expenses = []
        self.skipped_rows = 0

        for row in rows:
            try:
                expense = Expense(
                    row["date"],
                    row["category"],
                    row["description"],
                    row["amount"]
                )

                if (not expense.date or
                    not expense.category or
                    not expense.description or
                    expense.amount <= 0):
                    self.skipped_rows += 1
                    continue

                self.expenses.append(expense)

            except (ValueError, TypeError, KeyError):
                self.skipped_rows += 1

    def show_expenses(self):
        if not self.expenses:
            print("No expenses available.")
            return

        for expense in self.expenses:
            print(expense)

    def add_expense(self, date, category, description, amount):
        try:
            amount = float(amount)

            if amount <= 0:
                print("Amount must be greater than zero.")
                return False

            if not date.strip() or not category.strip() or not description.strip():
                print("All fields are required.")
                return False

            expense = Expense(date, category, description, amount)
            self.expenses.append(expense)

            print("Expense added successfully!")
            return True

        except ValueError:
            print("Invalid amount. Enter a number.")
            return False

    def search_expenses(self, keyword):
        keyword = keyword.strip().lower()

        results = [
            expense for expense in self.expenses
            if keyword in expense.description.lower()
        ]

        if results:
            for expense in results:
                print(expense)
        else:
            print("No matching expenses found.")

    def category_totals(self):
        totals = {}

        for expense in self.expenses:
            category = expense.category

            if category not in totals:
                totals[category] = 0

            totals[category] += expense.amount

        return totals
