# Day 4 Notes - Randomisation and Lists

import random
random_int = random.random() * 10
print(random_int)

random_float = random.uniform(1, 10)
print(random_float)

# Coin Tosser
random_heads_or_tails = random.randint(1, 2)
if random_heads_or_tails == 1:
    print("Heads")
elif random_heads_or_tails == 2:
    print("Tails")
else:
    print("Fuck you i win")

# List
fruits = ["apple", 'mangao', 'bannana']
fruits.extend(["watermelon", "hello"])
print(fruits)

# Random name of friend to pay
friend = ["angela", "john", "bob", "willson"]
random_friend = random.randint(0, 3)

# Option 1
print(friend[random_friend])
# Option 2
print(random.choice(friend))
