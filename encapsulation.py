#ENCAPSULATION binding data + methods into a single unit class

class BankAccount:
  def __init__(self,balance):
    self.__balance = balance    #private
    
  def deposit(self,amount):
    self.__balance += amount
    
  def withdraw(self,amount):
    if amount <= self.__balance:
      self.__balance -= amount
    else:
      print("Insufficient Balance")
      
  def show_balance(self):
    print("Balance:",self.__balance)
    
acc = BankAccount(1000)
acc.deposit(100)
acc.withdraw(200)
acc.show_balance()
