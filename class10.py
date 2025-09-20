class Bankaccount:
    def __init__(self,Account_holder,Balance=0):
        self.Account_holder=Account_holder
        self.Balance=Balance

    
    def check_balance(self):
        print(f"Account Holder Name {self.Account_holder}")
        print(f"balance => {self.Balance}")

    def deposit_amount(self):
        amount=int(input("Enter the deposit amount  : "))
        if amount<=0:
            print("Please enter the valid amount")
        
        else:
            self.Balance+=amount
            print(f"Account Holder Name {self.Account_holder}")
            print(f"balance => {self.Balance}")

    def withdraw_amount(self):
        amount=int(input("Enter the deposit amount  : "))
        if amount>self.Balance:
            print("Insufficient Balance!")

        else:
            self.Balance-=amount
            print(f"Account Holder Name {self.Account_holder}")
            print(f"balance => {self.Balance}")



def main():
    while True:
        print("1. Check Balance :")
        print("2. Deposit Money:")
        print("3. Withdraw Money:")
        print("4. Exit")

        choice=int(input("Enter the choice 1,2,3,4 : "))
        
        if choice==1:
            obj=Bankaccount("Anmol",1000)
            obj.check_balance()

        elif choice==2:
            obj.deposit_amount()
        
        elif choice==3:
            obj.withdraw_amount()
        
        elif choice==4:
            break

        else:
            print("Invalid choice !")



if __name__=="__main__":
    main()



