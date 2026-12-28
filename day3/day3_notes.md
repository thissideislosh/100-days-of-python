# Day 3 Notes - Control Flow and Logical Operators

Angela Yu Day 3. Goal: make program take decisions.

---

## 1. if / else - two paths

Program checks condition. True = if block runs. False = else block runs.

```python
water_level = 60
if water_level > 80:
    print("Drain water")
else:
    print("Continue")
```

Real example:

```python
age = int(input("Enter age: "))
if age >= 18:
    print("You can vote")
else:
    print("You cannot vote")
```

Remember:
- Colon `:` after condition is compulsory.
- Indentation (4 spaces) decides what is inside if/else.
- Only one block runs, never both.

---

## 2. Comparison operators

| Operator | Meaning | Example | Result |
|---|---|---|---|
| `>` | greater than | `5 > 3` | True |
| `<` | less than | `5 < 3` | False |
| `>=` | greater or equal | `5 >= 5` | True |
| `<=` | less or equal | `5 <= 4` | False |
| `==` | equal checking | `5 == 5` | True |
| `!=` | not equal | `5 != 5` | False |

Biggest trap:
- `=` gives value: `x = 5`
- `==` checks value: `x == 5`

Above means `>`, not `>=`.
- Above 10000: `amount > 10000` (10000 itself not included)
- 10000 or above: `amount >= 10000`

---

## 3. Nested if - decision inside decision

Use when second question only makes sense if first answer is yes.

```python
height = int(input("Height in cm: "))
if height >= 120:
    print("You can ride")
    age = int(input("Age: "))
    if age < 12:
        print("Pay Rs.5")
    elif age <= 18:
        print("Pay Rs.7")
    else:
        print("Pay Rs.12")
else:
    print("Too short to ride")
```

Treasure Island used nested if:
- Left -> then swim/wait -> then door colour.
- Wrong choice at any level = game over, next question never asked.

Indentation levels:
- Level 1 if: 0 spaces
- Inside it: 4 spaces
- Nested if inside: 4 spaces, its block: 8 spaces

---

## 4. elif - many choices, one winner

Python checks top to bottom. First True block runs. Rest are skipped.

```python
marks = int(input("Marks: "))
if marks >= 90:
    print("A grade")
elif marks >= 75:
    print("B grade")
elif marks >= 60:
    print("C grade")
elif marks >= 40:
    print("D grade")
else:
    print("Fail")
```

Order is everything:
- Wrong order example: `if marks >= 40` first would catch 95 also, A grade never runs.
- Rule: strongest / highest condition first, then go down.

BMI example:

```python
bmi = 24
if bmi < 18.5:
    print("Underweight")
elif bmi < 25:
    print("Normal")
elif bmi < 30:
    print("Overweight")
else:
    print("Obese")
```

---

## 5. Multiple if - all rules checked

Separate ifs do not skip each other. Use when extra options can add.

```python
bill = 0
size = "L"
if size == "S":
    bill += 15
elif size == "M":
    bill += 20
else:
    bill += 25

if pepperoni == "Y":   # extra, separate check
    bill += 3
if extra_cheese == "Y":  # extra, separate check
    bill += 1
print(bill)
```

Difference:
- elif chain = only ONE result.
- multiple if = MANY results can apply.

Pizza order project of Day 3 uses both together.

---

## 6. Logical operators - and, or, not

### and
Both must be True.

| A | B | A and B |
|---|---|---|
| True | True | True |
| True | False | False |
| False | True | False |
| False | False | False |

```python
if amount > 10000 and receiver == "unknown":
    print("Blocked: High Risk")
```

### or
At least one True is enough.

| A | B | A or B |
|---|---|---|
| True | True | True |
| True | False | True |
| False | True | True |
| False | False | False |

```python
if day == "saturday" or day == "sunday":
    print("Weekend")
```

### not
Reverses result.

```python
is_blocked = False
if not is_blocked:
    print("Allowed")
```

### Combining

```python
if (age >= 18 and has_id) or is_vip:
    print("Entry allowed")
```

Use brackets to make order clear.

---

## 7. Modulo % - remainder

```python
print(10 % 3)  # 1  (3*3=9, remainder 1)
print(10 % 2)  # 0
print(7 % 2)   # 1
```

Even / odd:

```python
number = int(input("Number: "))
if number % 2 == 0:
    print("Even")
else:
    print("Odd")
```

Leap year logic (Day 3 exercise):
- Divisible by 4 = leap year
- But divisible by 100 = not leap year
- Unless also divisible by 400 = leap year

```python
year = int(input("Year: "))
if year % 4 == 0:
    if year % 100 == 0:
        if year % 400 == 0:
            print("Leap year")
        else:
            print("Not leap year")
    else:
        print("Leap year")
else:
    print("Not leap year")
```

---

## 8. .lower() and .upper() for input

User can type Left, LEFT, left. Convert first, compare small.

```python
choice = input("Left or Right? ").lower()
if choice == "left":
    print("Continue")
elif choice == "right":
    print("Game Over")
else:
    print("Invalid choice")
```

Without .lower(), `left` fails if code checks `"Left"`.

---

## 9. Project 1 - Treasure Island (Angela)

Flow:
1. Left/Right -> Right = game over
2. Swim/Wait -> Swim = game over
3. Red/Blue/Yellow door -> only Yellow wins

Skills used: nested if, elif, else, .lower(), input.

My code: `day3.py` in this folder.

---

## 10. Project 2 - UPI Payment Guard (my practice)

Inputs: amount, day/night, known/unknown receiver, wrong PIN attempts.

Rules in correct order:
1. Amount <= 0 -> Invalid amount
2. PIN attempts >= 3 -> Blocked: too many attempts
3. Amount > 10000 and unknown receiver -> Blocked: High Risk
4. Amount > 5000 and night -> Hold: verify again
5. Else -> Payment Allowed

Skills used: elif order, and, >, <=, >=, .lower(), float/int input.

My code: `upi_payment_guard.py` in this folder.

Lesson: danger/invalid checks first, allowed last.

---

## 11. Common mistakes (mine + general)

1. `=` instead of `==` in condition.
2. `== 10000` when rule is above 10000 (`> 10000`).
3. `<= 3` when rule is 3 or more (`>= 3`). Direction matters.
4. Wrong elif order - weak condition first blocks strong one.
5. Forgetting `.lower()` - capital letter input fails.
6. Missing colon `:` after if/elif/else.
7. Wrong indentation - code runs outside block or error.
8. Using elif when multiple if needed (pizza extras).
9. Using multiple if when only one result needed (grades).

---

## 12. Quick revision - 30 seconds

- if/else = 2 paths
- elif = many paths, first True wins
- nested if = decision inside decision
- multiple if = all checked
- and = both True, or = one True, not = reverse
- % = remainder, even check is `% 2 == 0`
- .lower() = safe text input
- Order: invalid/danger first, allowed last

---

## 13. Practice questions for revision

1. Age checker: below 13 child, 13-19 teen, 20-59 adult, 60+ senior.
2. Even/odd checker using %.
3. Login checker: correct username and password = welcome, else denied.
4. Ticket price: height and age nested if.
5. Leap year checker.

Done Day 3: Treasure Island + UPI Payment Guard.
