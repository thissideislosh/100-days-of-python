# ============================================================
# DAY 3 - Control Flow and Logical Operators
# Topics  : if / elif / else, comparison operators,
#           modulo, nested if, logical operators (and, or, not)
# Project : Treasure Island
# ============================================================
print("Welcome to the Treasure Island")
choose1 = input("Choose the path (Right / Left)? ").lower()
if choose1 == "right":
    print("game over")
elif choose1 == "left":
    print("Continue")
    choose2 = input("Choose swim or wait? ").lower()
    if choose2 == "swim":
        print("Game Over")
    elif choose2 == "wait":
        print("continue ")
        choose3 = input("Choose red, blue, or yellow door? ").lower()
        if choose3 == "red":
            print("Game Over")
        elif choose3 == "blue":
            print("Game Over")
        elif choose3 == "yellow":
            print("You Win ")
        else:
            print("error")
    else:
        print("error")
else:
    print("error")