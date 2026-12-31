# Day 6 - Functions practice

# Defining a function
def greet():
    print("Hello")
    print("Welcome")

# Calling a function
greet()

# Function with parameters and return
def calculate_bill(days, per_day_charge):
    return days * per_day_charge

bill = calculate_bill(28, 120)
print(bill)

# Function with if/elif/else and return
def calculate_fine(late_days):
    if late_days == 0:
        return 0
    elif late_days <= 5:
        return late_days * 20
    else:
        return late_days * 50

print(calculate_fine(0))
print(calculate_fine(3))
print(calculate_fine(7))
