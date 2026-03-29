class Animal:   # Parent class
    def eat(self):
        print("Eating...")

class Dog(Animal):   # Child class
    def bark(self):
        print("Barking...")

d = Dog()
d.eat()   # inherited method
d.bark()

# Types (Parts) of Inheritance - 

# Single Inheritance

class Father:
    def house(self):
        print("Father's house")

class Son(Father):
    def bike(self):
        print("Son's bike")

s = Son()
s.house()
s.bike()

# Multiple Inheritance

class Father:
    def skills(self):
        print("Driving")

class Mother:
    def skills(self):
        print("Cooking")

class Child(Father, Mother):
    pass

c = Child()
c.skills()   # Father ka method call hoga (MRO)

# Multilevel Inheritance

class Grandfather:
    def land(self):
        print("Land property")

class Father(Grandfather):
    def house(self):
        print("House")

class Son(Father):
    def car(self):
        print("Car")

s = Son()
s.land()
s.house()
s.car()

# Hierarchical Inheritance

class Parent:
    def property(self):
        print("Parent property")

class Child1(Parent):
    pass

class Child2(Parent):
    pass

c1 = Child1()
c2 = Child2()

c1.property()
c2.property()

# Hybrid Inheritance

class A:
    def showA(self):
        print("A")

class B(A):
    def showB(self):
        print("B")

class C(A):
    def showC(self):
        print("C")

class D(B, C):
    def showD(self):
        print("D")

d = D()
d.showA()
d.showB()
d.showC()
d.showD()

# Important Concepts in Inheritance
# super() Function -Parent class ka method call karne ke liye

class Parent:
    def __init__(self):
        print("Parent constructor")

class Child(Parent):
    def __init__(self):
        super().__init__()   # parent call
        print("Child constructor")

c = Child()


# Method Overriding -Child apna version bana deta hai parent method ka
class Animal:
    def sound(self):
        print("Animal sound")

class Dog(Animal):
    def sound(self):
        print("Dog barks")

d = Dog()
d.sound()

# issubclass() & isinstance()
print(issubclass(Dog, Animal))   # True

d = Dog()
print(isinstance(d, Dog))        # True
print(isinstance(d, Animal))     # True