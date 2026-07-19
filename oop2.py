class BankAcount:
    def __init__(self,owner,balance):
        self.owner=owner
        self.balance=balance
    def deposit(self,amount):
        self.amount=amount
        self.balance+=self.amount
        return(self.balance)
b=BankAcount('Hasan',50)
print(b.balance)
b.deposit(100)
print(b.balance)