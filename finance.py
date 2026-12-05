from storage import load_transactions, save_transactions
from datetime import datetime
from reports import show_monthly_report, show_annual_report, category_wise_expenses, highest_spending_category, calculate_savings_percentage
import uuid

def finance_menu(username):
    while True:
        print("\n====================================")
        print("       PERSONAL FINANCE MENU")
        print("====================================")
        print("Welcome,", username)
        print("1. Add Income")
        print("2. Add Expense")
        print("3. View Transactions")
        print("4. Monthly Report")
        print("5. Annual Report")
        print("6. Edit Transaction")
        print("7. Delete Transaction")
        print("8. Logout")
        print("9. Category-wise Expense Analysis")
        print("10. Highest Spending Category")
        print("11. Savings Percentage Analysis")


        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            add_income(username)
        elif choice == "2":
            add_expense(username)
        elif choice == "3":
            view_transactions(username)
        elif choice == "4":
            while True:
                try:
                    year = int(input("Enter year: "))

                    if year < 2000 or year > 2100:
                        print("Please enter a valid year!")
                    else:
                        break

                except ValueError:
                    print("Please enter a valid year!")

            while True:
                try:
                    month = int(input("Enter month (1-12): "))

                    if month < 1 or month > 12:
                        print("Please enter a month between 1 and 12!")
                    else:
                        break

                except ValueError:
                    print("Please enter a valid month!")

            show_monthly_report(username, year, month)
        elif choice == "5":
            while True:
                try:
                    year = int(input("Enter year: "))

                    if year < 2000 or year > 2100:
                        print("Please enter a valid year!")
                    else:
                        break

                except ValueError:
                    print("Please enter a valid year!")

            show_annual_report(username, year)
        elif choice == "6":
            edit_transaction(username)

        elif choice == "7":
            delete_transaction(username)

        elif choice == "8":
            print("Logging out...")
            break

        elif choice == "9":
            while True:
                try:
                    year = int(input("Enter year: "))

                    if year < 2000 or year > 2100:
                        print("Please enter a valid year!")
                    else:
                        break

                except ValueError:
                    print("Please enter a valid year!")

            while True:
                try:
                    month = int(input("Enter month (1-12): "))

                    if month < 1 or month > 12:
                        print("Please enter a month between 1 and 12!")
                    else:
                        break

                except ValueError:
                    print("Please enter a valid month!")

            category_wise_expenses(username, year, month)

        elif choice == "10":
            while True:
                try:
                    year = int(input("Enter year: "))

                    if year < 2000 or year > 2100:
                        print("Please enter a valid year!")
                    else:
                        break

                except ValueError:
                    print("Please enter a valid year!")

            while True:
                try:
                    month = int(input("Enter month (1-12): "))

                    if month < 1 or month > 12:
                        print("Please enter a month between 1 and 12!")
                    else:
                        break

                except ValueError:
                    print("Please enter a valid month!")

            highest_spending_category(username, year, month)

        elif choice == "11":
            while True:
                try:
                    year = int(input("Enter year: "))

                    if year < 2000 or year > 2100:
                        print("Please enter a valid year!")
                    else:
                        break

                except ValueError:
                    print("Please enter a valid year!")

            while True:
                try:
                    month = int(input("Enter month (1-12): "))

                    if month < 1 or month > 12:
                        print("Please enter a month between 1 and 12!")
                    else:
                        break

                except ValueError:
                    print("Please enter a valid month!")

            calculate_savings_percentage(username, year, month)

        else:
            print("Invalid choice! Please select a number between 1 and 11.")

def get_required_input(prompt):
    while True:
        value = input(prompt).strip()

        if value:
            return value
        else:
            print("This field cannot be empty!")

def add_income(username):
    transactions = load_transactions()
    for user_transactions in transactions.values():
        for transaction in user_transactions:
            if "id" not in transaction:
                transaction["id"] = str(uuid.uuid4())[:8]

    save_transactions(transactions)

    if username not in transactions:
        transactions[username] = []

    print("\n===== ADD INCOME =====")

    while True:
        try:
            amount = float(input("Enter income amount: "))

            if amount <= 0:
                print("Amount must be greater than zero!")
            else:
                break

        except ValueError:
            print("Please enter a valid number!")

    category = get_required_input("Enter income category: ")
    description = get_required_input("Enter description: ")

    transaction = {
        "id": str(uuid.uuid4())[:8],
        "type": "Income",
        "amount": amount,
        "category": category,
        "description": description,
        "date": datetime.now().strftime("%Y-%m-%d")
    }

    transactions[username].append(transaction)

    save_transactions(transactions)

    print("\nIncome added successfully!")



def add_expense(username):
    transactions = load_transactions()

    if username not in transactions:
        transactions[username] = []

    print("\n===== ADD EXPENSE =====")

    while True:
        try:
            amount = float(input("Enter expense amount: "))

            if amount <= 0:
                print("Amount must be greater than zero!")
            else:
                break

        except ValueError:
            print("Please enter a valid number!")

    category = get_required_input("Enter expense category: ")
    description = get_required_input("Enter description: ")

    transaction = {
        "id": str(uuid.uuid4())[:8],
        "type": "Expense",
        "amount": amount,
        "category": category,
        "description": description,
        "date": datetime.now().strftime("%Y-%m-%d")
    }

    transactions[username].append(transaction)

    save_transactions(transactions)

    print("\nExpense added successfully!")



def view_transactions(username):
    transactions = load_transactions()
    for user_transactions in transactions.values():
        for transaction in user_transactions:
            if "id" not in transaction:
                transaction["id"] = str(uuid.uuid4())[:8]

    save_transactions(transactions)

    print("\n===== YOUR TRANSACTIONS =====")

    if username not in transactions or not transactions[username]:
        print("No transactions found!")
        return

    for index, transaction in enumerate(transactions[username], start=1):
        print("\nTransaction:", index)
        print("Transaction ID:", transaction.get("id", "Old transaction"))
        print("Type:", transaction["type"])
        print("Amount: ₹", transaction["amount"])
        print("Category:", transaction["category"])
        print("Description:", transaction["description"])
        print("--------------------------------")


def edit_transaction(username):
    transactions = load_transactions()

    if username not in transactions or not transactions[username]:
        print("No transactions available!")
        return

    view_transactions(username)

    transaction_id = input("\nEnter Transaction ID to edit: ").strip()

    selected = None

    for transaction in transactions[username]:
        if transaction.get("id") == transaction_id:
            selected = transaction
            break

    if selected is None:
        print("Transaction ID not found!")
        return

    print("\nLeave blank to keep the existing value.")

    while True:
        amount = input(
            f"New amount [{selected['amount']}]: "
        ).strip()

        if not amount:
            break

        try:
            amount = float(amount)
            if amount <= 0:
                print("Amount must be greater than zero!")
            else:
                selected["amount"] = amount
                break
        except ValueError:
            print("Enter a valid number!")

    category = input(
        f"New category [{selected['category']}]: "
    ).strip()

    if category:
        selected["category"] = category

    description = input(
        f"New description [{selected['description']}]: "
    ).strip()

    if description:
        selected["description"] = description

    save_transactions(transactions)
    print("\nTransaction updated successfully!")


def delete_transaction(username):
    transactions = load_transactions()

    if username not in transactions or not transactions[username]:
        print("No transactions available!")
        return

    view_transactions(username)

    transaction_id = input("\nEnter Transaction ID to delete: ").strip()

    selected = None

    for transaction in transactions[username]:
        if transaction.get("id") == transaction_id:
            selected = transaction
            break

    if selected is None:
        print("Transaction ID not found!")
        return

    print("\nSelected transaction:")
    print("Type:", selected["type"])
    print("Amount:", selected["amount"])
    print("Category:", selected["category"])

    confirm = input(
        "Are you sure you want to delete it? (yes/no): "
    ).strip().lower()

    if confirm == "yes":
        transactions[username].remove(selected)
        save_transactions(transactions)
        print("Transaction deleted successfully!")
    else:
        print("Deletion cancelled.")
