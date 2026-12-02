# Encapsulation is the OOP concept of combining data and the methods 
# that operate on it within a class, 
# while controlling how that data is accessed or modified.
# Python uses naming conventions and properties to support encapsulation.

class Bankaccount:
    def __init__(self, balance):
        self.__balance = balance

    def deposit(self, ammount):
        if ammount > 0 :
            self.__balance += ammount

    def get_balance(self):
        return self.__balance

account = Bankaccount(1000)
account.deposit(500)
print(account.get_balance())