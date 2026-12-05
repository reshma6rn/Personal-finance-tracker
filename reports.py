from storage import load_transactions

def calculate_monthly_summary(username, year, month):
    transactions = load_transactions()

    total_income = 0
    total_expenses = 0

    if username not in transactions:
        return total_income, total_expenses

    for transaction in transactions[username]:

        transaction_date = transaction.get("date")

        if not transaction_date:
            continue

        transaction_year = int(transaction_date[:4])
        transaction_month = int(transaction_date[5:7])

        if transaction_year == year and transaction_month == month:

            if transaction["type"] == "Income":
                total_income += transaction["amount"]

            elif transaction["type"] == "Expense":
                total_expenses += transaction["amount"]

    return total_income, total_expenses


def calculate_annual_summary(username, year):
    total_income = 0
    total_expenses = 0

    for month in range(1, 13):
        income, expenses = calculate_monthly_summary(
            username, year, month
        )

        total_income += income
        total_expenses += expenses

    return total_income, total_expenses

def show_annual_report(username, year):
    income, expenses = calculate_annual_summary(username, year)

    savings = income - expenses
    accumulated = calculate_carry_forward(username, year, 12)

    print("\n====================================")
    print("           ANNUAL REPORT")
    print("====================================")
    print("User:", username)
    print("Year:", year)
    print("------------------------------------")
    print("Total Income: ₹", income)
    print("Total Expenses: ₹", expenses)
    print("------------------------------------")
    print("Annual Savings: ₹", savings)
    print("Accumulated Savings: ₹", accumulated)
    print("====================================")

def show_monthly_report(username, year, month):

    income, expenses = calculate_monthly_summary(
        username, year, month
    )

    savings = income - expenses

    month_names = [
        "January", "February", "March", "April",
        "May", "June", "July", "August",
        "September", "October", "November", "December"
    ]

    print("\n====================================")
    print("          MONTHLY REPORT")
    print("====================================")

    print("User:", username)
    print("Month:", month_names[month - 1], year)

    print("------------------------------------")
    print("Total Income: ₹", income)
    print("Total Expenses: ₹", expenses)
    print("------------------------------------")
    print("Monthly Savings: ₹", savings)
    print("====================================")



def calculate_carry_forward(username, year, month):

    accumulated_savings = 0

    for current_month in range(1, month + 1):

        income, expenses = calculate_monthly_summary(
            username, year, current_month
        )

        monthly_savings = income - expenses

        accumulated_savings += monthly_savings

    return accumulated_savings

if __name__ == "__main__":
    income, expenses = calculate_monthly_summary("rintu", 2026, 12)

    print("\n===== DECEMBER MONTHLY TEST =====")
    print("Total Income: ₹", income)
    print("Total Expenses: ₹", expenses)
    print("Monthly Savings: ₹", income - expenses)

    accumulated = calculate_carry_forward("rintu", 2026, 12)

    print("Accumulated Savings: ₹", accumulated)



def category_wise_expenses(username, year, month):
    transactions = load_transactions()

    category_totals = {}

    if username not in transactions:
        print("No transactions found!")
        return

    for transaction in transactions[username]:

        if transaction["type"] != "Expense":
            continue

        transaction_date = transaction.get("date")

        if not transaction_date:
            continue

        transaction_year = int(transaction_date[:4])
        transaction_month = int(transaction_date[5:7])

        if transaction_year == year and transaction_month == month:

            category = transaction["category"]
            amount = transaction["amount"]

            if category not in category_totals:
                category_totals[category] = 0

            category_totals[category] += amount

    print("\n===== CATEGORY-WISE EXPENSE ANALYSIS =====")

    if not category_totals:
        print("No expenses found for this month.")
        return

    for category, total in category_totals.items():
        print(f"{category}: ₹{total:.2f}")


def highest_spending_category(username, year, month):
    transactions = load_transactions()

    category_totals = {}

    if username not in transactions:
        print("No transactions found!")
        return

    for transaction in transactions[username]:

        if transaction["type"] != "Expense":
            continue

        transaction_date = transaction.get("date")

        if not transaction_date:
            continue

        transaction_year = int(transaction_date[:4])
        transaction_month = int(transaction_date[5:7])

        if transaction_year == year and transaction_month == month:

            category = transaction["category"]
            amount = transaction["amount"]

            category_totals[category] = (
                category_totals.get(category, 0) + amount
            )

    print("\n===== HIGHEST SPENDING CATEGORY =====")

    if not category_totals:
        print("No expenses found for this month.")
        return

    highest_category = max(category_totals, key=category_totals.get)

    print("Highest spending category:", highest_category)
    print(f"Total spent: ₹{category_totals[highest_category]:.2f}")



def calculate_savings_percentage(username, year, month):
    transactions = load_transactions()

    total_income = 0
    total_expenses = 0

    if username not in transactions:
        print("No transactions found!")
        return

    for transaction in transactions[username]:

        transaction_date = transaction.get("date")

        if not transaction_date:
            continue

        transaction_year = int(transaction_date[:4])
        transaction_month = int(transaction_date[5:7])

        if transaction_year == year and transaction_month == month:

            if transaction["type"] == "Income":
                total_income += transaction["amount"]

            elif transaction["type"] == "Expense":
                total_expenses += transaction["amount"]

    print("\n===== SAVINGS PERCENTAGE ANALYSIS =====")
    print(f"Total Income: ₹{total_income:.2f}")
    print(f"Total Expenses: ₹{total_expenses:.2f}")

    if total_income == 0:
        print("Savings percentage cannot be calculated because income is zero.")
        return

    savings = total_income - total_expenses
    savings_percentage = (savings / total_income) * 100

    print(f"Monthly Savings: ₹{savings:.2f}")
    print(f"Savings Percentage: {savings_percentage:.2f}%")
