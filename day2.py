# ============================================================
# DAY 2 - Understanding Data Types and How to Manipulate Strings
# Topics  : Data types, type checking, type conversion,
#           maths operations, f-strings
# Project : Tip Calculator (tip_calculator.py)
# ============================================================

# ------------------------------------------------------------
# 1. SUBSCRIPTING
# Every character in a string has a position (index).
# Counting starts from 0, so "Hello"[0] gives the first letter: H
# ------------------------------------------------------------
print("Hello"[0])

# ------------------------------------------------------------
# 2. STRING (str)
# Text inside quotes. Adding two strings joins them together,
# it does not add them like numbers. "123" + "345" = "123345"
# ------------------------------------------------------------
print("123" + "345")

# ------------------------------------------------------------
# 3. INTEGER (int)
# A whole number, no decimal point. Maths works normally:
# 123 + 345 = 468
# ------------------------------------------------------------
print(123 + 345)

# ------------------------------------------------------------
# 4. LARGE INTEGER
# Underscores make big numbers easy for humans to read.
# Python ignores them. 123_456_789 is the same as 123456789
# ------------------------------------------------------------
print(123_456_789)

# ------------------------------------------------------------
# 5. FLOAT (float)
# A number with a decimal point, used for money, weight, etc.
# ------------------------------------------------------------
print(234.12354)

# ------------------------------------------------------------
# 6. BOOLEAN (bool)
# Only two possible values: True or False.
# Used later for decisions (if / else).
# ------------------------------------------------------------
print(True)
print(False)

# ------------------------------------------------------------
# 7. TYPE CHECKING - type()
# type() tells us what kind of data a value is.
# This helps find errors: a number in quotes is still a string.
# ------------------------------------------------------------
print(type(1234))      # <class 'int'>
print(type(123.234))   # <class 'float'>
print(type(False))     # <class 'bool'>
print(type("1234"))    # <class 'str'>

# ------------------------------------------------------------
# 8. TYPE CONVERSION (type casting)
# Changing one data type into another.
# int("123") turns the string "123" into the number 123,
# so now maths works: 123 + 456 = 579
# ------------------------------------------------------------
print(int("123") + int("456"))

# ------------------------------------------------------------
# 9. PAUSE CHALLENGE
# Problem: a string and a number cannot be joined with +
# Fix: convert the number into a string with str() first.
# len() counts the letters in the name.
# ------------------------------------------------------------
print("Number of letters in your name: " + str(len(input("Enter your name: "))))

# ------------------------------------------------------------
# 10. MATHS OPERATIONS - PEMDAS
# Python follows this order: Parentheses, Exponents,
# Multiplication, Division, Addition, Subtraction.
# 3 * (3 + 3 / 3 - 3) = 3 * (3 + 1 - 3) = 3 * 1 = 3.0
# ------------------------------------------------------------
print(3 * (3 + 3 / 3 - 3))

# ------------------------------------------------------------
# 11. ASSIGNMENT OPERATORS
# Shortcuts like +=, -=, *=, /=  (example: score += 1)
# Already known, so skipped in practice.
# ------------------------------------------------------------

# ------------------------------------------------------------
# 12. f-STRING
# The clean way to put a variable inside a string.
# Write f before the quotes and the variable in { }.
# No need for + and str() again and again.
# ------------------------------------------------------------
age = 12
print(f"My age is {age}")
