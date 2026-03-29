# @classmethod in Python -“Method jo class ke saath kaam karta hai, object ke saath nahi”
# Syntax
class MyClass:

    @classmethod
    def my_method(cls):
        print("This is class method")
# cls → class ka reference (like self for object)

# Basic Example
class Student:
    school_name = "ABC School"   # class variable

    @classmethod
    def get_school(cls):
        return cls.school_name

print(Student.get_school())

# Important Concept 1: Modify Class Variable
class Employee:
    company = "Google"

    @classmethod
    def change_company(cls, new_name):
        cls.company = new_name

Employee.change_company("Microsoft")

print(Employee.company)   # Microsoft
 # Class variable change ho gaya sab objects ke liye

# Important Concept 2: Alternative Constructor
class Student:

    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    @classmethod
    def from_string(cls, data):
        name, marks = data.split("-")
        return cls(name, int(marks))

s = Student.from_string("Vikas-90")

print(s.name)   # Vikas
print(s.marks)  # 90
# String se object create kiya → alternative constructor

# Class Method Object se bhi call ho sakta hai
obj = Student("Aman", 80)
print(obj.get_school())   # allowed

# Real-Life Example
class Bank:
    bank_name = "SBI"

    @classmethod
    def change_bank(cls, name):
        cls.bank_name = name

b1 = Bank()
b2 = Bank()

Bank.change_bank("HDFC")

print(b1.bank_name)  # HDFC
print(b2.bank_name)  # HDFC
# Sab objects ke liye change

# Advanced Example
class Circle:

    pi = 3.14

    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return self.pi * self.radius * self.radius

    @classmethod
    def set_pi(cls, value):
        cls.pi = value

Circle.set_pi(3.14159)

c = Circle(5)
print(c.area())