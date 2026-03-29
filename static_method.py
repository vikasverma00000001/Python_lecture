# @staticmethod in Python-Class se related hota hai but class/object ke data (self / cls) use nahi karta

class MyClass:
    @staticmethod
    def my_method():
        print("This is static method")

# Basic Example
class MathUtils:

    @staticmethod
    def add(a, b):
        return a + b

# Call without object
print(MathUtils.add(2, 3))   # 5

# Object banane ki zarurat nahi
# self use nahi hota

# Static Method vs Instance vs Class Method
# Feature	Instance Method	Class Method	Static Method
# First parameter	self	cls	❌ none
# Access object	✅	❌	❌
# Access class	✅	✅	❌
# Use case	object logic	class logic	utility work

# Real-Life Example
class Temperature:

    @staticmethod
    def celsius_to_fahrenheit(c):
        return (c * 9/5) + 32

print(Temperature.celsius_to_fahrenheit(30))  # 86

# Static Method vs Class Method 

class Demo:

    @staticmethod
    def static_method():
        print("No access to class")

    @classmethod
    def class_method(cls):
        print("Access class:", cls)

Demo.static_method()
Demo.class_method()

