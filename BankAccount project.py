

# Project BankAccount
class BankAccount:
    def __init__(self, owner_name,  balance=0):
        self.owner_name = owner_name
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount

    def withdraw(self, amount):
        if amount > self.balance:
            print("Insufficient balance!")
        else:
            self.balance -= amount

    def __str__(self):
        return "Account for " + self.owner_name + " with balance: $" + str(self.balance)


account1 = BankAccount("John Doe", 700)

print(account1)

account1.deposit(300)
account1.withdraw(1500)

print(account1)

# Encapsulation-----putting all the methods in single class
# privacy conventions-----data hide----public,protected,private
# balance,pin code
class Acccount:
    def __init__(self, name, balance,pin):
        # attributes
     self.name=name  #public
     self._balance=balance  #protected
     self.__pin=pin  #private
     
obj=Acccount("Rimsha",5000,1212)
print(obj.name)
print(obj._balance)
print(obj._Acccount__pin)

