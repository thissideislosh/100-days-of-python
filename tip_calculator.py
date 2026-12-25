# ============================================================
# DAY 2 PROJECT - TIP CALCULATOR
# Takes the total bill, adds the tip percentage,
# then splits the final amount equally between people.
# Example: bill $150, tip 12%, 5 people -> $33.6 each
# ============================================================

print("Welcome to the tip calculator!")

# float() because a bill can have paise/cents, like 150.50
total_bill = float(input("What was the total bill? $ "))

# Tip percentage, then: bill + (bill x tip / 100)
tip = int(input("How much tip would you like to give? 10, 12 or 15? "))
tips_calc = total_bill * tip / 100 + total_bill

# Split the total-with-tip equally
share = int(input("How many people to split the bill? "))
shares_calc = tips_calc / share

# round() keeps only 2 decimal places, like real money
final_price = round(shares_calc, 2)
print(f"Each person should pay: ${final_price}")
