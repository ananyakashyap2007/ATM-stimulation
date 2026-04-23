from balance import display_balance
from deposit import deposit_money
from withdraw import withdraw_money
from statement import show_statement

def main():
    balance = 10000.00
    statement = []
    while True:
        print("\n ====== ATM MENU ======")
       
        print("\n1.display balance")
        print("\n2.deposit money")
        print("\n3.withdraw money")
        print("\n4.display statement")
        print("\n5.exit")
        choice = input("enter your choice:")
        if choice == '1':
            display_balance(balance)
        elif choice == '2':
            balance = deposit_money(balance,statement)
          
        elif choice == '3':
            balance =  withdraw_money(balance,statement)
            
        elif choice == '4':
            
         show_statement(statement)
        elif choice == '5':
            print("thank you")
            break
        else:
            print("invalid choice")
if __name__ == "__main__":
      main()                      
    