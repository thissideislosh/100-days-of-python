# Day 5 Notes - For Loops and Range

## 1. For loop with a list
A for loop repeats code for every item in a list.

```python
fruits = ["Apple", "Banana", "Mango"]
for fruit in fruits:
    print(fruit)
```

The variable `fruit` takes one item at a time. Its name can be anything.

## 2. range()
`range` makes a sequence of numbers for the loop.

```python
for i in range(5):
    print(i)  # 0, 1, 2, 3, 4

for i in range(1, 101):
    print(i)  # 1 to 100, 101 is not included
```

Key point: the last number in range is never included.

## 3. Loop with index
When three lists must be read together, loop over the index:

```python
subjects = ["Physics", "Chemistry"]
attended = [18, 34]
total = [30, 40]
for i in range(2):
    print(subjects[i], attended[i], total[i])
```

`i` is 0 first, then 1. Same index = same subject in all lists.

## 4. Repeating a task many times

```python
password = []
for i in range(5):
    password.append(random.choice(letters))
```

The loop runs 5 times, one random letter is added each time.

## 5. List to normal text

```python
password_list = ['d', 's', 'a', 'f']
password = "".join(password_list)  # "dsaf"
```

Without join, build the text in a loop:

```python
password = ""
for x in password_list:
    password += x
```

## 6. FizzBuzz - order matters
Check both conditions first, otherwise 15 stops at Fizz:

```python
for i in range(1, 101):
    if i % 3 == 0 and i % 5 == 0:
        print("FizzBuzz")
    elif i % 3 == 0:
        print("Fizz")
    elif i % 5 == 0:
        print("Buzz")
    else:
        print(i)
```

Divisible check is `%`, not `/`. `i % 3 == 0` means remainder is zero.

## 7. Project 1 - Password Generator
- Ask how many letters, symbols, numbers
- Three loops pick random characters with `random.choice`
- Combine the three lists
- `random.shuffle` mixes the order so characters are not grouped
- Joining the list makes the final password text

## 8. Project 2 - Attendance Recovery Engine
Percentage formula:

```python
percent = attended[i] / total[i] * 100
```

- 75% or above = SAFE, below = DANGER
- Danger subjects go into a danger list with `append`

Classes to attend in a row to reach 75%:

```python
need = 3 * total - 4 * attended
# Physics: 3*30 - 4*18 = 18, check (18+18)/(30+18) = 75%
```

Classes that can be missed while staying at 75%:

```python
miss = int(4 * attended / 3 - total)
# Chemistry: int(45.33 - 40) = 5
```

`int()` cuts the decimal because half a class cannot be missed.

## 9. Common mistakes today
- Using `/` instead of `%` for divisible check
- Checking Fizz before FizzBuzz, so 15 never reaches FizzBuzz
- Printing the number every time instead of only in else
- Adding percent to the danger list instead of the subject name
- Thinking remaining percentage gives remaining classes - it does not, use the formula
- Final print inside the loop instead of after it

## 10. Quick revision
- `for x in list` = one item at a time
- `range(1, 101)` = 1 to 100
- `range(5)` = 0 to 4, loop runs 5 times
- Same index reads matching items from parallel lists
- `append` adds to the end of a list
- `random.shuffle` mixes a list in place
- `" ".join(list)` makes text from a list
