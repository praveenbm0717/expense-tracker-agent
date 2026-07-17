import json
import os
from datetime import datetime

from config import DATABASE_FILE


def load_expenses():
    """
    Load all expenses from the JSON database.
    """

    if not os.path.exists(DATABASE_FILE):
        return []

    try:
        with open(DATABASE_FILE, "r", encoding="utf-8") as file:
            return json.load(file)

    except json.JSONDecodeError:
        return []


def save_expenses(expenses):
    """
    Save the complete expense list.
    """

    with open(DATABASE_FILE, "w", encoding="utf-8") as file:
        json.dump(
            expenses,
            file,
            indent=4,
            ensure_ascii=False
        )


def add_record(record):
    """
    Add one expense to the database.
    """

    expenses = load_expenses()

    expenses.append(record)

    save_expenses(expenses)


def clear_database():
    """
    Remove every expense.
    """

    save_expenses([])


def get_dashboard_stats():
    """
    Returns statistics for dashboard cards.
    """

    expenses = load_expenses()

    if not expenses:
        return {
            "total": 0,
            "today": 0,
            "month": 0,
            "highest": 0,
            "transactions": 0
        }

    total = 0
    today = 0
    month = 0
    highest = 0

    current_date = datetime.now().strftime("%d-%m-%Y")
    current_month = datetime.now().strftime("%m-%Y")

    for expense in expenses:

        amount = float(expense["amount"])
        total += amount

        if amount > highest:
            highest = amount

        date = expense["date"]

        if current_date in date:
            today += amount

        if current_month in date:
            month += amount

    return {
        "total": total,
        "today": today,
        "month": month,
        "highest": highest,
        "transactions": len(expenses)
    }


def get_recent_expenses(limit=5):

    expenses = load_expenses()

    return list(reversed(expenses[-limit:]))