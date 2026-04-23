def withdraw_money(balance , statement):
    amount = float(input("enter the amount:"))
    if (amount <= balance) and (amount>0):
        balance -= amount
        statement.append(f"withdrew:{amount}")
        print("withdraw successfully")
    else:
        print("invalid input")
    return balance         