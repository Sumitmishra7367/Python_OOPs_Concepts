class BankAccount:
    def __init__(self, owner, initial_balance=0):
        self.owner =owner
        self.__balance = initial_balance    #The balance is private

    def deposite(self, amount):
        if amount > 0:
            self.__balance +=amount
            print(f"Deposited:{self.amount}\nCurrent Balance:{self.__balance}")

        else:
            print("please enter amount!")


    def withdraw(self, amount):
        if amount <=0:
            print("Please enter the amount to withdraw")
        elif amount > self.__balance:    
            print("Insufficient balance!")

        else:
            self.__balance-=amount


    def get_balance(self):

        return self.__balance
    

my_account=BankAccount("Sumit", 1000)
print(f"The owner name  is : {my_account.owner}")
print(f"Account Owner:{my_account.get_balance()}")



    

