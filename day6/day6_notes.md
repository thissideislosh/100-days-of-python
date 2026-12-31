# Day 6 Notes - Functions

## 1. What is a function?
A function is a block of code with a name. Write it once, use it many times by calling its name. It keeps code clean and avoids repetition.

## 2. Defining a function

```python
def greet():
    print("Hello")
    print("Welcome")
```

- `def` starts the function definition
- `greet` is the function name
- `()` holds the inputs (parameters)
- `:` ends the first line
- Indented lines below belong to the function

Defining a function does not run it. Nothing prints yet.

## 3. Calling a function

```python
greet()
greet()
```

Each call runs the whole block again. Two calls print Hello/Welcome twice.

## 4. Indentation
Indentation decides what is inside the function:

```python
def greet():
    print("Inside")
print("Outside")
```

`Outside` is not part of the function, so it prints immediately when the file runs, even without calling greet().

## 5. Parameters - giving input to a function

```python
def calculate_bill(days, per_day_charge):
    return days * per_day_charge

bill = calculate_bill(28, 120)  # bill = 3360
```

- `days` and `per_day_charge` are parameters
- 28 and 120 are the values passed in the call
- The same function works for any student, any number of days

## 6. Return - getting output from a function
`return` sends a value back to the caller and stops the function.

```python
def calculate_fine(late_days):
    if late_days == 0:
        return 0
    elif late_days <= 5:
        return late_days * 20
    else:
        return late_days * 50
```

Only one return runs, depending on the condition.

Print vs return:
- `print` only shows a value on screen, the program cannot use it later
- `return` gives the value back, so it can be stored and used in calculations

## 7. Why separate functions?
In the Mess Bill project, bill, fine and discount are three separate functions:

```python
bill = calculate_bill(days_eaten[i], per_day_charge)
fine = calculate_fine(late_days_list[i])
discount = calculate_discount(bill, early_days_list[i])
total = bill + fine - discount
```

- Each function does one job
- A mistake in the fine rule is fixed in one place only
- The main loop stays short and readable

## 8. Project - Mess Bill + Late Fine Engine
Rules:
- Bill = days eaten x Rs 120 per day
- Fine: 0 late days = no fine, 1-5 days late = Rs 20/day, more than 5 = Rs 50/day
- Discount: paid 3+ days early = 10% off the bill
- Total = bill + fine - discount

Output:
- Aman: bill 3360, fine 0, discount 336, total 3024
- Riya: bill 3600, fine 60, discount 0, total 3660
- Kabir: bill 3000, fine 350, discount 0, total 3350
- Sana: bill 3600, fine 0, discount 0, total 3600

## 9. Common mistakes
- Defining a function but never calling it, then wondering why nothing runs
- Forgetting the colon after `def name()`
- Wrong indentation: code meant for the function placed outside it
- Using print inside the function when the value is needed later; use return
- Passing values in the wrong order in the call

## 10. Quick revision
- `def name():` defines, `name()` calls
- Parameters are inputs, return is the output
- Indentation decides the function body
- One function, one job
- Return a value when the program needs it later; print only to display
