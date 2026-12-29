# ============================================================
# DAY 4 - Randomisation and Lists
# Topics  : random module, lists, nested lists
# Project : 0 1 2
# ============================================================
# Write your code below.

import random
hands = ["rock","paper","scissor"]
print("Rock       Paper        Scissor")
your_choice = input("Enter your choice : ").lower()
print(f'Your choice is ---> {your_choice}')

random_computer = random.choice(hands)
print(f"Computer made -->{random_computer}")

if random_computer == "rock" and your_choice == "scissor":
    print("Computer Wins")
elif random_computer == "rock" and your_choice == "paper":
    print("You Win")
elif random_computer == "rock" and your_choice == "rock":
    print("Match Draw")
elif random_computer == "paper" and your_choice == "paper":
    print("Match Draw")
elif random_computer == "scissor" and your_choice == "scissor":
    print("Match Draw")
elif random_computer == "paper" and your_choice == "rock":
    print("Computer wins")
elif random_computer == "paper" and your_choice == "scissor":
    print("You Win")
elif random_computer == "scissor" and your_choice == "paper":
    print("Computer Wins")
elif random_computer == "scissor" and your_choice == "rock":
    print("You win")
else:print("Typer your choices correctly")