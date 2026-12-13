#1. Say Hello: Write a function called greet(name) that prints "Hello, " followed by the name. Call it 3 times with 3 different names.

def greet(name):
    print(f"Hello, {name}!")

greet("Alice")
greet("Bob")
greet("Charlie")

#2. Double It: Write a function called double(number) that returns the number times 2. Call it with 5, then print the answer. Then call it with a number you pick and print that answer too.
def double(number):
    return number * 2

result1 = double(5)
print(result1)

result2 = double(10)
print(result2)