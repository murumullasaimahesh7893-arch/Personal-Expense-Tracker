import logging
from transactions import transactions

def calculate_balance() -> int:

    total_income = 0
    total_expenses = 0

    for i in transactions:

        if i["type"] == "Income":
            total_income += i["amount"]

        else:
            total_expenses += i["amount"]

    balance = total_income - total_expenses

    print("Total Income:", total_income)
    print("Total Expenses:", total_expenses)
    print("Remaining Balance:", balance)

    logging.info("Balance calculated successfully")

    return balance