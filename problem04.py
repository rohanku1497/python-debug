def calculate_balance(transactions):
    balance = 0

    for t in transactions:

        if 'amount' not in t.keys():
                balance+=0
                continue

        elif t["type"] == "deposit":
            balance += t["amount"]

        elif t["type"] == "withdraw":
            balance -= t["amount"]

        else:
            balance += 0

    return balance


transactions = [
    {"type": "deposit", "amount": 100},
    {"type": "withdraw", "amount": 40},
    {"type": "withdraw"},
    {"type": "bonus", "amount": 500},
]

print(calculate_balance(transactions))