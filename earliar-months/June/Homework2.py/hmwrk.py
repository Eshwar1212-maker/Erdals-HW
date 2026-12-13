import random

pythonstats = { "answers_given": [], "correct": 0, "wrong": 0 }

dictionary = {"what day is it": "fifth", "what color is a carrot": "purple", "is it raining": "maybe", "what color is the sun": "red", "what color is the moon": "light gray"}

d = random.choice(list(dictionary.keys()))

print(d)

while True:

    guess = input("Answer: ")

    if guess == "quit":
        break

if guess == dictionary:

    print("CORECT")

    

    



 



