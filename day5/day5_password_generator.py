# ============================================================
# Day 5 - Password Generator
# ============================================================
# What it does:
#   - Asks how many letters, symbols and numbers you want
#   - Picks each character randomly using for loops
#   - Shuffles everything so the order is unpredictable
#   - Joins the list into one final password
# Concepts used: for loop, range(), lists, random.choice,
#                random.shuffle, append, join
# ============================================================

import random

# --- Step 1: Ask the user ---

lett = int(input("How many letters would you like in your password : "))
print(lett)
sym = int(input("How many symbols would you like in your password : "))
print(sym)
num = int(input("How many numbers would you like in your password : "))
print(num)
# for i in range(0,10)
#     random_letters = random.randint()
# print(random_letters)
# random_symbols = random.randint
letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']

numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']
# --- Step 3: Pick random characters with loops ---
numbers_pass = []
symbols_pass = []
letters_pass = []
for i in range(num):
    numbers_pass.append(random.choice(numbers))

    
for i in range(sym):
    symbols_pass.append(random.choice(symbols))

for i in range(lett):
    letters_pass.append(random.choice(letters))


password_list = numbers_pass+symbols_pass+letters_pass

# Shuffle: mix the order so numbers/symbols/letters
# are not grouped together - makes password harder to guess
random.shuffle(password_list)
password = "".join(password_list)
print(password)