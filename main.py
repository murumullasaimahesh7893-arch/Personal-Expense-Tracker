
from fastapi import FastAPI
from pydantic import BaseModel

from income import add_income
from expense import add_expense
from balance import calculate_balance
from transactions import transactions

app = FastAPI(title="Personal Expense Tracker API")


# Request models

class IncomeRequest(BaseModel):
    amount: int


class ExpenseRequest(BaseModel):
    amount: int
    category: str


# Home route

@app.get("/")
def home():
    return {
        "message": "Welcome to Personal Expense Tracker API"
    }


# Add income

@app.post("/income")
def create_income(data: IncomeRequest):

    if data.amount <= 0:
        return {"error": "Income must be greater than zero"}

    add_income(data.amount)

    return {
        "message": "Income added successfully",
        "amount": data.amount
    }


# Add expense

@app.post("/expense")
def create_expense(data: ExpenseRequest):

    if data.amount <= 0:
        return {"error": "Expense must be greater than zero"}

    add_expense(data.amount, data.category)

    return {
        "message": "Expense added successfully",
        "amount": data.amount,
        "category": data.category
    }


# Calculate balance

@app.get("/balance")
def get_balance():

    total_income = sum(
        t["amount"] for t in transactions
        if t["type"] == "Income"
    )

    total_expenses = sum(
        t["amount"] for t in transactions
        if t["type"] == "Expense"
    )

    return {
        "total_income": total_income,
        "total_expenses": total_expenses,
        "remaining_balance": total_income - total_expenses
    }


# Show all transactions

@app.get("/transactions")
def get_transactions():
    return transactions
