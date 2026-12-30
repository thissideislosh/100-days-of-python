# ============================================================
# Day 5 - Attendance Recovery Engine
# ============================================================
# What it does:
#   - Loops through 5 subjects with attended/total classes
#   - Prints percentage and SAFE (75%+) or DANGER (below 75%)
#   - DANGER: classes to attend in a row to reach 75%
#   - SAFE: classes that can be missed, still staying at 75%
#   - Prints the final danger list
# Concepts used: for loop, range(), parallel lists, index,
#                if/else, append, percentage formula
# ============================================================


import random
subjects = ["Physics", "Chemistry", "English", "Maths", "Cyber"]
attended = [18, 34, 30, 20, 45]
total = [30, 40, 40, 40, 50]


# physics
safe_list = []
danger_list = []

for i in range(0,5):
    percent = attended[i]/total[i]*100
    # print(percent)
    if percent >= 75:
        safe_list.append(subjects[i])
        print('SAFE',safe_list)
        safe = int(4*attended[i]/3 - total[i])
        print(subjects[i], percent, "SAFE, can miss", safe)
    else:
        
        danger_list.append(subjects[i])
        print("DANGER",danger_list)
        keep_up = 75-attended[i]/total[i]*100
        danger = 3*total[i] - 4*attended[i]
        print(subjects[i], percent, "DANGER, attend", danger)
        
print("Danger list:", danger_list)
        
        
         
