class BankAccount:
    def __init__(self,owner,balance=0):
        self.owner=owner
        self.balance=balance

    def deposit(self,amount):
        self.balance+=amount

    def withdraw(self,amount):
        if self.balance>=amount:
            self.balance-=amount
        else:
            print("insufficient funds")
    
    def get_balance(self):
        return self.balance
    
#object
account=BankAccount("Cherono",250)
account.deposit(100)
account.withdraw(500)
print(f"Balance is ",account.get_balance())

account1=BankAccount("Trizah",600)
account1.deposit(600)
account1.withdraw(400)
print(f"{account1.owner} your balance is",account1.get_balance())