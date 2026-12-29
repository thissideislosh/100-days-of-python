# Day 4 Notes - Randomisation and Lists

## 1. random module
Import first: `import random`

- `random.randint(0, 2)` gives 0, 1 or 2. Both ends included.
- `random.random()` gives decimal between 0 and 1.
- `random.choice(list)` picks one item from a list. Only ONE argument, the list.

```python
import random
hands = ["rock", "paper", "scissor"]
computer = random.choice(hands)
```

Wrong: `random.choice("rock", "paper", "scissor")` - error, too many arguments.

Number version:

```python
computer_number = random.randint(0, 2)
computer = hands[computer_number]
```

Trap: `random.randint` gives a number. Do not compare it with text like `"rock"`. Numbers have no quotes: `0` is a number, `"0"` is text.

## 2. Lists

```python
passengers = ["Aman", "Riya", "Kabir"]
print(passengers[0])   # Aman, counting starts at 0
print(passengers[-1])  # Kabir, last item
passengers[0] = "Arman"  # change item
```

- `.append(x)` adds one item at end.
- `.extend(list)` adds all items of another list. It returns None, do not save its result.
- `.remove(x)` removes first matching item.
- `.pop(index)` removes item at index and gives it back.
- `.index(x)` gives position of item.
- `x in list` checks if item exists.
- List par `.lower()` nahi lagta. `.lower()` only works on text/string input.

## 3. No repeat trick

Choose, then remove. Removed item cannot come again.

```python
passenger = random.choice(passengers)
passengers.remove(passenger)
```

## 4. Nested lists

List inside a list.

```python
seats = [["S1-12", "S1-13"], ["S2-5", "S2-6"]]
print(seats[0])     # ["S1-12", "S1-13"] poora coach
print(seats[0][1])  # S1-13
```

Trap: `random.choice(seats)` picks a whole coach list, not one seat.
Fix: flatten first.

```python
all_seats = seats[0] + seats[1]
# ["S1-12", "S1-13", "S2-5", "S2-6"]
```

Remove from the same list you chose from: `all_seats.remove(seat)`, not `seats.remove(seat)`.

`[]` in output means empty list, everything removed.

## 5. Project 1 - Rock Paper Scissors

- User types rock/paper/scissor, `.lower()` on input.
- Computer: `random.choice(hands)`.
- All 9 combinations with if/elif, else = invalid choice.
- My text version is better than number version, user does not type 0/1/2.

## 6. Project 2 - IRCTC Tatkal + Waiting List Engine

- 6 passengers, 4 seats nested by coach, flatten seats.
- 4 allotments: choice + remove passenger, choice + remove seat, append to confirmed lists.
- Remaining 2 passengers = waiting list WL1, WL2.
- Cancellation only for confirmed passenger: check `name in confirmed_names`.
- Find index, pop name and seat, WL1 promoted into cancelled seat, WL2 becomes WL1.
- Wrong/waiting name: error, no promotion.
- Final chart: confirmed 4, waiting 1, vacant 0, nobody lost, nobody duplicate.

## 7. Common mistakes

1. `random.choice(a, b, c)` instead of `random.choice(list)`.
2. Comparing number with text: `0 == "0"` is False.
3. `.lower()` on a list.
4. Choosing from nested list directly, whole inner list comes.
5. Removing from wrong list.
6. Saving result of `extend()` or `append()`, both return None.
7. Cancellation check on waiting list instead of confirmed list.
8. Forgetting to save confirmed names/seats in lists.

## 8. Quick revision

- randint = random number, choice = random item from list
- Index starts at 0, -1 is last
- append one, extend many, remove by value, pop by index
- No repeat = choice + remove
- Nested list: `list[outer][inner]`, flatten with `+`
