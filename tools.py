from datetime import datetime

from database import (
    load_expenses,
    add_record,
    save_expenses,
)


# ---------------------------------
# Tool 1
# ---------------------------------
def add_expense(amount: float, category: str):
    """
    Record a new expense with the given amount and category.

    Args:
        amount: The amount of money spent.
        category: What the money was spent on (e.g. Food, Fuel, Shopping).
    """

    expense = {
        "amount": float(amount),
        "category": category.title(),
        "date": datetime.now().strftime("%d-%m-%Y %H:%M")
    }

    add_record(expense)

    return (
        f"Expense added successfully.\n"
        f"₹{amount:.2f} - {category.title()}"
    )


# ---------------------------------
# Tool 2
# ---------------------------------
def list_expenses():
    """
    List every recorded expense, one per line.
    """

    expenses = load_expenses()

    if not expenses:
        return "No expenses found."

    output = []

    for i, expense in enumerate(expenses, start=1):

        output.append(
            f"{i}. ₹{expense['amount']:.2f} | "
            f"{expense['category']} | "
            f"{expense['date']}"
        )

    return "\n".join(output)


# ---------------------------------
# Tool 3
# ---------------------------------
def get_total():
    """
    Return the total amount spent across all expenses.
    """

    expenses = load_expenses()

    total = sum(expense["amount"] for expense in expenses)

    return f"₹{total:.2f}"


# ---------------------------------
# Tool 4
# ---------------------------------
def category_total(category: str):
    """
    Return the total amount spent in a single category, e.g. Food or Fuel.

    Args:
        category: The category to total up.
    """

    expenses = load_expenses()

    total = sum(
        expense["amount"]
        for expense in expenses
        if expense["category"].lower() == category.lower()
    )

    return (
        f"Total spent on "
        f"{category.title()}: ₹{total:.2f}"
    )


# ---------------------------------
# Tool 5
# ---------------------------------
def highest_expense():
    """
    Return the single largest recorded expense.
    """

    expenses = load_expenses()

    if not expenses:
        return "No expenses found."

    highest = max(
        expenses,
        key=lambda expense: expense["amount"]
    )

    return (
        f"Highest Expense\n\n"
        f"Amount : ₹{highest['amount']:.2f}\n"
        f"Category : {highest['category']}\n"
        f"Date : {highest['date']}"
    )


# ---------------------------------
# Tool 6
# ---------------------------------
def delete_last_expense():
    """
    Delete the most recently added expense.
    """

    expenses = load_expenses()

    if not expenses:
        return "No expenses to delete."

    deleted = expenses.pop()

    save_expenses(expenses)

    return (
        f"Deleted\n"
        f"₹{deleted['amount']:.2f} "
        f"({deleted['category']})"
    )


# ---------------------------------
# Tool 7
# ---------------------------------
def clear_all_expenses():
    """
    Delete every recorded expense, resetting the tracker.
    """

    save_expenses([])

    return "All expenses have been deleted."


# ---------------------------------
# Tool 8
# ---------------------------------
def expense_summary():
    """
    Return a full summary: total spent, per-category breakdown, and the
    highest single expense.
    """

    expenses = load_expenses()

    if not expenses:
        return "No expenses found."

    total = sum(e["amount"] for e in expenses)

    highest = max(
        expenses,
        key=lambda e: e["amount"]
    )

    categories = {}

    for expense in expenses:

        category = expense["category"]

        categories[category] = (
            categories.get(category, 0)
            + expense["amount"]
        )

    summary = [
        f"Total Expenses : {len(expenses)}",
        f"Total Amount : ₹{total:.2f}",
        "",
        "Category Breakdown:"
    ]

    for category, amount in categories.items():

        summary.append(
            f"• {category}: ₹{amount:.2f}"
        )

    summary.append("")
    summary.append(
        f"Highest Expense: ₹{highest['amount']:.2f} ({highest['category']})"
    )

    return "\n".join(summary)