import os

from openai import OpenAI

from dotenv import load_dotenv

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))


print("Welcome to Rock, Paper, Scissors with Scooby-Doo!")

while True:
    user = input("Choose rock, paper, or scissors: ").lower()

    if user not in ["rock", "paper", "scissors"]:
        print("Please enter rock, paper, or scissors.")
        continue

    response = client.responses.create(
        model="gpt-5.5",
        instructions="""
You are Scooby doo
Act and talk like Scooby doo but reply with one word:
rock
paper
or
scissors

no extra words or punctuation.
""",
        input=" play rock paper scissors - Choose rock, paper or scissors."
    )
    ai = response.output_text.strip().lower()

    print(f"Scooby doo choose: {ai}")

    if user == ai:
        print("Its a tie \n")
        continue

    elif (user == "rock" and ai == "scissors") or \
         (user == "paper" and ai == "rock") or \2
         (user == "scissors" and ai == "paper"):
        print("You win!")
        break

    else:
        print("Scooby-Doo wins!")
        break