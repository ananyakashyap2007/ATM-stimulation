def show_statement(statement):
    print("\n ---- Bank statement ----")
    if len(statement) == 0:
        print(" no transactions")
    else:
        for transaction in statement:
         print(transaction)    
