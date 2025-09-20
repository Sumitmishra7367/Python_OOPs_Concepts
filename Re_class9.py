class Bank:
    def __init__(self,account_holder,balance):
        self.account_holder=account_holder
        self.balance=balance
    
    def check_balance(self):
        print(f"Account Holder Name : {self.account_holder}")
        print(f"Your current balance : {self.balance}")

    def deposit_amount(self):
        amount=int(input("Enter The Deposit Amount : "))
        if amount<0:
            print("Please enter the amount should be more than zero")
        else:
            self.balance+=amount
            print(f"Congratulation : your Amount {amount} is successfully deposit")
            print(f"Your Current balance is : {self.balance}")

    def withdrawn_amount(self):
        amount=int(input("Enter the withdraw amount : "))
        if amount>self.balance:
            print("Insufficient funds !")
        else:
            self.balance-=amount
            print(f"Great :: Your amount {amount} is successfuly Withdrawn ")
            print(F"Your current balance is : {self.balance}")


def main():
    obj=Bank("Sumit",0)

    while True:
        print("________Please select the Number : ______")
        print("1. check balance ")
        print("2. Deposit amount ")
        print("3. withdraw Amount ")
        print("4. Exit ")
        print("==============================")

        choice=int(input("Enter the choice 1,2,3,4  : "))
        if choice==1:
            obj.check_balance()
        elif choice==2:
            obj.deposit_amount()
        elif choice==3:
            obj.withdrawn_amount()
        elif choice==4:
            print("Exit the Program !")
            break
        else:
            print("Invalid choice ! \n_____Please select a Valid choice_____")
        

if __name__=="__main__":
    main()