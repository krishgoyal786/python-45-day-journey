from datetime import date
from pathlib import Path

EXPENSE_FILE = Path(__file__).parent / "expenses.txt"


def add_expense():
    item = input("What did you spend on? ")

    while True:
        try:
            amount = float(input("How much did it cost? "))
            break
        except ValueError:
            print("Please enter a valid number (for example: 50 or 25.5).")

    today = date.today()
    with open(EXPENSE_FILE, "a") as file:
        file.write(f"{today},{item},{amount}\n")

    print(f"Saved: {item} - {amount} on {today}")


def view_expenses():
    try:
        with open(EXPENSE_FILE, "r") as file:
            lines = file.readlines()

        if len(lines) == 0:
            print("No expenses recorded yet.")
            return

        total = 0
        print("\n--- YOUR EXPENSES ---")
        for line in lines:
            day, item, amount_text = line.strip().split(",")
            # line.strip() removes the hidden \n (newline) at the end:  like 
            #  "2026-12-18,Tea,25.5\n" → "2026-12-18,Tea,25.5" 
            #  \n nu remover karan laye use hunda h 
            amount = float(amount_text)
            total = total + amount
            print(f"{day} | {item} | Rs. {amount}")

        print(f"Total Spent: Rs. {total}")
    except FileNotFoundError:
        print("No expenses recorded yet.")


while True:
    print("\n--- DAILY EXPENSE LOG ---")
    print("1. Add expense")
    print("2. View expenses & total")
    print("3. Exit")

    choice = input("Choose (1-3): ")

    if choice == "1":
        add_expense()
    elif choice == "2":
        view_expenses()
    elif choice == "3":
        print("Goodbye!")
        break
    else:
        print("Invalid choice.")
