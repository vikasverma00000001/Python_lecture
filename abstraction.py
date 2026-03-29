# Abstraction (OOPs)- Unnecessary (internal) details ko hide karna aur sirf important features dikhana
# Python me abstraction mainly 2 types

# 1. Data Abstraction -Sirf required data expose karna, baaki hide

class BankAccount:
    def __init__(self, balance):
        self.__balance = balance   # hidden data

    def deposit(self, amount):
        self.__balance += amount

    def get_balance(self):
        return self.__balance

acc = BankAccount(1000)
acc.deposit(500)
print(acc.get_balance())   # 1500
        
# 2. Control Abstraction - User ko sirf function use karna hota hai, logic hidden hota hai

def make_tea():
    boil_water()
    add_tea()
    add_sugar()

def boil_water():
    print("Boiling water")

def add_tea():
    print("Adding tea")

def add_sugar():
    print("Adding sugar")

make_tea()

# Abstraction using Abstract Class
# Python me abstraction implement hota hai:
# ABC (Abstract Base Class) ke through

# Abstract Class & Method
# Abstract class me abstract methods hote hain
# Child class ko unhe implement karna padta hai

from abc import ABC, abstractmethod

class Vehicle(ABC):   # abstract class

    @abstractmethod
    def start(self):
        pass

class Car(Vehicle):
    def start(self):
        print("Car starts with key")

class Bike(Vehicle):
    def start(self):
        print("Bike starts with button")

c = Car()
b = Bike()

c.start()
b.start()

# Important Points
# Abstract class ka object create nahi hota ❌
# Abstract method me body nahi hoti
# Child class ko override karna mandatory hai