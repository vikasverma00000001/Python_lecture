# Encapsulation ka matlab hota hai:
# Data (variables) aur methods (functions) ko ek class ke andar bundle karna + data ko direct access se protect karna
# Data hiding + controlled access”
# Encapsulation mainly 3 cheezon par based hota hai:

# 1. Data Hiding (Access Control)

class Student:
    def __init__(self):
        self.name = "Vikas"      # public
        self._age = 20           # protected
        self.__marks = 90        # private

s = Student()

print(s.name)      # ✅
print(s._age)      # ⚠️ (allowed but not recommended)
# print(s.__marks) ❌ error

# 2. Getter & Setter Methods- Controlled access dena private data ko

class BankAccount:

    def __init__(self, balance):
        self.__balance = balance   # private

    # getter
    def get_balance(self):
        return self.__balance

    # setter
    def set_balance(self, amount):
        if amount > 0:
            self.__balance = amount

acc = BankAccount(1000)

print(acc.get_balance())   # 1000

acc.set_balance(2000)
print(acc.get_balance())   # 2000


# 3. Data Binding (Wrapping Data + Methods)-Data aur functions ek class me bundled hote hain
class Car:

    def __init__(self, speed):
        self.__speed = speed

    def accelerate(self):
        self.__speed += 10

    def show_speed(self):
        print(self.__speed)

c = Car(50)
c.accelerate()
c.show_speed()