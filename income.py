import logging
from transactions import transactions

def add_income(amount: int) -> None:

    if amount <= 0:
        logging.error("Invalid income amount: %s", amount)
        print("Income must be greater than zero!")
        return

    transactions.append({
        "type": "Income",
        "amount": amount
    })

    logging.info("Income added: Rs.%s", amount)

    print("Income added successfully!")