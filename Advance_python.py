# 1. Decorators - Function ko modify karta hai bina uska code change kiye.
def my_decorator(func):
    def wrapper():
        print("Before function")
        func()
        print("After function")
    return wrapper

@my_decorator
def say_hello():
    print("Hello")

say_hello()
# “Decorators allow us to extend function behavior without modifying its structure, following the open-closed principle.”

# 2. Generators - Memory efficient iterator using yield
def count_up(n):
    for i in range(n):
        yield i

for num in count_up(3):
    print(num)

# “Generators are used for lazy evaluation and help optimize memory usage for large datasets.”

# 3. Iterators- Object jisme __iter__() aur __next__() hota hai
nums = [1,2,3]
it = iter(nums)

print(next(it))
print(next(it))
# Iterator protocol enables custom looping behavior in Python using iter and next methods.

# 4. Context Manager (with) - Resource management (file, DB connection)
with open("file.txt", "w") as f:
    f.write("Hello")
# Context managers ensure proper resource handling using enter and exit methods.

# 5. Lambda Function - Anonymous one-line function
square = lambda x: x*x
print(square(5))
# “Lambda functions are used for short, inline operations where defining a full function is unnecessary.”

# 6. List Comprehension - 
squares = [x*x for x in range(5)]
# “List comprehensions provide a concise and readable way to create lists.”

# 7. Deep Copy vs Shallow Copy
import copy

a = [[1,2],[3,4]]
b = copy.copy(a)       # shallow
c = copy.deepcopy(a)  # deep
# “Shallow copy copies references, while deep copy creates independent objects.”

# 8. Magic Methods (Dunder Methods)
class A:
    def __init__(self, x):
        self.x = x

    def __str__(self):
        return f"Value is {self.x}"

obj = A(10)
print(obj)
# “Magic methods allow operator overloading and custom object behavior in Python.”

# 9. Exception Handling
try:
    x = 10/0
except ZeroDivisionError:
    print("Error")
# “Exception handling improves program stability by managing runtime errors gracefully.”