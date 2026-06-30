# Data Protection is done by this concept in Bank systems to protect the confidential data like Bank Balance,etc. from other users
'''
 class BankAccount:
     def __init__(a, user, balance):
         a.user = user         
         a.__balance = balance  

    
     def get_balance(a):
         return a.__balance

     def deposit(a, amount):
         if amount > 0:
             a.__balance += amount

 account = BankAccount("JP", 11000)
 account.deposit(5000)
 print(account.get_balance())
'''

class BankAccount:
# Constructor - Initialize name and balance
    def __init__(self,name,balance):
        self.name=name
        self.__balance=balance
# Getters - gives access to the balance or private entity
    def get_balance(self):
        return self.__balance
# Setters -
    def set_balance(self,amount):
        if amount>0:
            self.__balance+= amount
        else:
            print('Invalid Balance Amount')
# Main
account= BankAccount('K',500)
#print(account.__balance)
print(account.get_balance())
account.set_balance(500)
print('Total after adding',account.get_balance())