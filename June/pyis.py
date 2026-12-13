#1. Roller Coaster: Ask for your age with input() and turn it into a number with int(). If your age is 8 or more, print "You can ride the roller coaster!". Otherwise, print "Maybe next year!"

#age = int(input("How old are you "))
#if age >= 8:
   # print("You can ride the roller coaster")
#else:
   # print("Maybe next year")

#2. Favorite Foods: Make a list of 5 of your favorite foods. Print the whole list. Then use a for loop to print each food on its own line.

#favorite_eats = ["pizza", "ice cream", "pasta", "salad", "tacos"]
#print("My favorite eats are:")
#for food in favorite_eats:
    #print(food)
#_______________________________________________________________________________________________________________________________________________________________________________________________________________)
#3. Mini Quiz Game: Make a variable score = 0. Ask 3 questions with input(). Each time you get one right, add 1 to score (use if). At the end, print your score.

#score = 0

#question1 = input("what is 1 + 1")

#if question1 == "2":
  #  score += 1  

   # Question2 = input("what is 2 + 2")
#if Question2 == "4":
   # score += 1

   # Question3 = input("what is 3 + 3") 

    #if Question3 == "6":
     #   score += 1

#print(f"Your score is {score}") 


#_______________________________________________________________________________________________________________________________________________________________________________________________________________)



#4. Keep Playing: Use a while loop that keeps asking "Do you want to keep playing? (yes/no)" and only stops when you type "no". Print "Thanks for playing!" at the end.

while True:
    answer = input("Do you want to keep playing? (ye/ne) ")
    if answer.lower() == "ne":
        break
print("bye")


#_______________________________________________________________________________________________________________________________________________________________________________________________________________)
