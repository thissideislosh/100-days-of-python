# ============================================================
# Day 6 - Mess Bill + Late Fine Engine
# ============================================================
# What it does:
#   - Calculates the mess bill for 4 students
#   - Adds a late fine for delayed payment
#   - Gives a discount for early payment
#   - Prints the final amount each student must pay
# Concepts used: functions (def), calling functions,
#                parameters, return, for loop, if/elif/else
# ============================================================

# ---------- Step 1: Function to calculate the basic bill ----------
def calculate_bill(days, per_day_charge):
    return days * per_day_charge


# ---------- Step 2: Function to calculate the late fine ----------
# Fine rule:
#   paid on time (0 late days)  -> no fine
#   1 to 5 days late            -> Rs 20 per day
#   more than 5 days late       -> Rs 50 per day
def calculate_fine(late_days):
    if late_days == 0:
        return 0
    elif late_days <= 5:
        return late_days * 20
    else:
        return late_days * 50


# ---------- Step 3: Function to calculate the discount ----------
# Discount rule:
#   paid 3 or more days early -> 10% discount on the bill
#   otherwise                 -> no discount
def calculate_discount(bill, early_days):
    if early_days >= 3:
        return bill * 10 / 100
    else:
        return 0


# ---------- Step 4: Student data ----------
students = ["Aman", "Riya", "Kabir", "Sana"]
days_eaten = [28, 30, 25, 30]
late_days_list = [0, 3, 7, 0]
early_days_list = [5, 0, 0, 1]
per_day_charge = 120

# ---------- Step 5: Calculate and print each student's bill ----------
for i in range(4):
    bill = calculate_bill(days_eaten[i], per_day_charge)
    fine = calculate_fine(late_days_list[i])
    discount = calculate_discount(bill, early_days_list[i])
    total = bill + fine - discount
    print(students[i], "| Bill:", bill, "| Fine:", fine,
          "| Discount:", discount, "| Total to pay:", total)
