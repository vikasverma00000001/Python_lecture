class Car:
    # attribute
    brand = "Toyota"
    color = "Red"

    # method (function inside class)
    def drive(self):
        print("The car is driving")

# object create
mycar_1 = Car()
mycar_2 = Car()

print(mycar_1.brand)   # Toyota
print(mycar_1.color)   # Red
mycar_1.drive()        # The car is driving

print(mycar_2.brand)   # Toyota
print(mycar_2.color)   # Red
mycar_2.drive()