
def deposit_money(balance, amount):
    if amount > 0:
        balance = balance + amount
    else:
        print("Invalid Deposit Amount")

    return balance


balance = 10000
balance = deposit_money(balance, 2000)

print("Updated Balance:", balance)
