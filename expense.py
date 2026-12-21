import logging
from transactions import transactions

def add_expense(amount: int, category: str) -> None:

    if amount <= 0:
        logging.error("Invalid expense amount: %s", amount)
        print("Expense must be greater than zero!")
        return

    transactions.append({
        "type": "Expense",
        "amount": amount,
        "category": category
    })

    logging.info(
        "Expense added: Rs.%s | Category: %s",
        amount, category
    )

    print("Expense added successfully!")