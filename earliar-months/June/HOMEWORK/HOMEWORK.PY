animals = {"dog": "woof","cat": "meow","cow": "moo","duck": "quack","sheep": "baa"}


animal = input("Enter an animal name: ")

if animal in animals:
    print(f"A {animal} says {animals[animal]}!")
else:
    print("Unknown animal!")