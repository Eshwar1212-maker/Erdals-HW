import random

points = 100

 
print(f"you have {points} points")
guess = input("Guess heads or tails: ")

while True:

    bet = int(input("Enter bet amount: "))

    if bet > points:
        print("You don't have enough points!")
    else:
        break

flip = random.choice(["heads", "tails"])
print("It was:", flip)

if guess == flip:
    points += bet
    print("You won!")
else:
    points -= bet
    print("You lost!")

print("Points left:", points)
        

#Start with 100 points. Each round, guess heads or tails AND bet some points. Win the bet if you're right, lose it if you're wrong. Game ends when you quit OR hit 0 points.

#Hints:

#Use random.choice(["heads", "tails"]) for the flip

#Check if the bet is more than their points — if so, print "You don't have enough points!" and ask again

#If points hit 0, end automatically

#Expected Output: