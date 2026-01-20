class Bank:
    def interest(self):
        print("Bank intrest")

class SavingsAccount(Bank):
    def interest(self):
        print("Savings interest")

class CurrentAccounts(Bank):
    def interest(self):
        print("No interest")  

SavingsAccount().interest()
CurrentAccounts().interest()
