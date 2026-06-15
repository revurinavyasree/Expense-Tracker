import pandas as pd
import matplotlib.pyplot as plt
from datetime import datetime
import os

FILE_NAME = "expenses.csv"


# Create CSV if not exists
if not os.path.exists(FILE_NAME):
    df = pd.DataFrame(
        columns=["Date", "Category", "Amount", "Description"]
    )
    df.to_csv(FILE_NAME, index=False)


def add_expense():
    print("\n--- Add Expense ---")

    category = input(
        "Category (Food/Travel/Shopping/Bills/Entertainment/Others): "
    )

    amount = float(input("Amount: ₹"))

    description = input("Description: ")

    date = datetime.now().strftime("%Y-%m-%d")

    expense = pd.DataFrame({
        "Date": [date],
        "Category": [category],
        "Amount": [amount],
        "Description": [description]
    })

    expense.to_csv(
        FILE_NAME,
        mode="a",
        header=False,
        index=False
    )

    print("✅ Expense Added Successfully!")


def view_expenses():
    print("\n--- All Expenses ---")

    df = pd.read_csv(FILE_NAME)

    if df.empty:
        print("No expenses found.")
        return

    print(df.to_string(index=False))


def category_summary():
    print("\n--- Category Summary ---")

    df = pd.read_csv(FILE_NAME)

    if df.empty:
        print("No expenses found.")
        return

    summary = df.groupby("Category")["Amount"].sum()

    print(summary)


def monthly_summary():
    print("\n--- Monthly Summary ---")

    df = pd.read_csv(FILE_NAME)

    if df.empty:
        print("No expenses found.")
        return

    total = df["Amount"].sum()

    average = df["Amount"].mean()

    highest_category = (
        df.groupby("Category")["Amount"]
        .sum()
        .idxmax()
    )

    print(f"Total Expenses: ₹{total:.2f}")
    print(f"Average Expense: ₹{average:.2f}")
    print(f"Highest Spending Category: {highest_category}")


def generate_chart():
    print("\nGenerating Chart...")

    df = pd.read_csv(FILE_NAME)

    if df.empty:
        print("No expenses found.")
        return

    summary = df.groupby("Category")["Amount"].sum()

    os.makedirs("charts", exist_ok=True)

    plt.figure(figsize=(8, 5))
    summary.plot(kind="bar")

    plt.title("Expenses by Category")
    plt.ylabel("Amount (₹)")
    plt.tight_layout()

    plt.savefig("charts/expense_chart.png")

    print("📊 Chart saved to charts/expense_chart.png")


while True:

    print("\n===== Expense Tracker =====")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Category Summary")
    print("4. Monthly Summary")
    print("5. Generate Chart")
    print("6. Exit")

    choice = input("\nChoose Option: ")

    if choice == "1":
        add_expense()

    elif choice == "2":
        view_expenses()

    elif choice == "3":
        category_summary()

    elif choice == "4":
        monthly_summary()

    elif choice == "5":
        generate_chart()

    elif choice == "6":
        print("Goodbye!")
        break

    else:
        print("Invalid Choice. Try Again.")