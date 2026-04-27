from models import data
from datetime import datetime

def get_balance():
    return data.balance

def deposit(amount):
    data.balance += amount
    data.transactions.append({
        "type": "Deposit",
        "amount": amount,
        "date": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    })

def withdraw(amount):
    if amount <= 0:
        return "Invalid"

    if amount > data.balance:
        return "Insufficient"

    data.balance -= amount
    data.transactions.append({
        "type": "Withdraw",
        "amount": amount,
        "date": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    })

    return "Success"

def get_statement():
    return data.transactions