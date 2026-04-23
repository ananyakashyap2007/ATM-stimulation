def deposit_money(balance , statement):
    amount = float(input("enter the amount"))
    if amount > 0:
        balance += amount 
        statement.append(f"deposited:{amount}")
        print("deposit successfull")
    else: 
        print("invalid amount")
    return balance     


            
