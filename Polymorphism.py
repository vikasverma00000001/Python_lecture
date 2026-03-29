class Bird:
    def sound(self):
        print("Bird sound")

class Sparrow(Bird):
    def sound(self):
        print("Chirp")

class Crow(Bird):
    def sound(self):
        print("Caw")

for b in [Sparrow(), Crow()]:
    b.sound()

# Polymorphism mainly 2 types
# 1. Method Overloading

class MathOps:
    def add(self, a, b=0, c=0):
        return a + b + c

m = MathOps()
print(m.add(2, 3))     
print(m.add(2, 3, 4))   


# 2. Method Overriding

class Animal:
    def sound(self):
        print("Animal makes sound")

class Dog(Animal):
    def sound(self):
        print("Dog barks")

class Cat(Animal):
    def sound(self):
        print("Cat meows")

a = Animal()
d = Dog()
c = Cat()

a.sound()
d.sound()
c.sound()

