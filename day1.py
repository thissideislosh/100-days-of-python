# DAY 1 
# Topic --> String

print("hello"+"angela")
print("hello\nhello angela")

# After there is an normal 5 line code error fix exercise

# Topic --- > The Python Input Function

print("Hello "+ input("What is your name ? ")+"!")

# Python Variables 

username = input("What is your name ? ")
length = len(username)
print(length)

# Question -- > We have 2 variables glass1 and glass2. glass1 contains milk and glass2 contains juice. Write 3 lines of code to switch the contents of the variables. You are not allowed to type the words "milk" or "juice". You are only allowed to use variables to solve this exercise.

glass1 = "milk"
glass2 = "juice"
glass2,glass1 = glass1,glass2
print(glass1,glass2)
