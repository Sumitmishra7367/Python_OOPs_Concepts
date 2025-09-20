class BankAccount:
    def __init__(self, account_holder, balance=0):
        self.account_holder= account_holder
        self.balance = balance
    
    def check_balance(self):
        print(f"Accound Holder Name:{self.account_holder}")        
        print(f"Balance:{self.balance}")

    def deposite_money(self):
        amount = int(input("Enter the amount you want to deposite:"))
        if amount <=0:
            print("Amount should be more than zero!")

        else:
            self.balance+=amount
            print(f"Amount:{amount} deposited successfully!")
            print(f"current balance:{self.balance}")

    def withdraw_money(self):
        amount= int(input("Enter the amount you want to withdraw:"))
        if amount>self.balance:
            print("Insufficient Balance!")

        else:
            self.balance-=amount
            print(f"Amount{amount} has debited from your account")
            print(f"current balance:{self.balance}")


def main():

    obj= BankAccount("Anmol", 1000)
    while True:
        print("1.-Check balance")
        print("2.-Deposite Money")
        print("3-Withdraw")
        print("4-Exit")
        
        choice = int(input("Enter the number 1, 2, 3, 4:"))

        if choice == 1:
            obj.check_balance()
        elif choice == 2:
            obj.deposite_money()

        elif choice == 3:
            obj.withdraw_money()

        elif choice == 4:
            break
        else:
            print("Invalid Number!")

    
if __name__ == "__main__":
    main()
    

    






