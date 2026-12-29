# ============================================================
# My Day 4 Project - IRCTC Tatkal + Waiting List Engine
# 6 passengers, 4 seats, 2 waiting, 1 cancellation, WL1 promotion
# ============================================================
import random

passengers = ["Aman", "Riya", "Kabir", "Sana", "Rohan", "Meera"]
seats = [["S1-12", "S1-13"], ["S2-5", "S2-6"]]
all_seats = seats[0] + seats[1]

confirmed_names = []
confirmed_seats = []

# Allotment 1
passenger = random.choice(passengers)
passengers.remove(passenger)
seat = random.choice(all_seats)
all_seats.remove(seat)
confirmed_names.append(passenger)
confirmed_seats.append(seat)

# Allotment 2
passenger = random.choice(passengers)
passengers.remove(passenger)
seat = random.choice(all_seats)
all_seats.remove(seat)
confirmed_names.append(passenger)
confirmed_seats.append(seat)

# Allotment 3
passenger = random.choice(passengers)
passengers.remove(passenger)
seat = random.choice(all_seats)
all_seats.remove(seat)
confirmed_names.append(passenger)
confirmed_seats.append(seat)

# Allotment 4
passenger = random.choice(passengers)
passengers.remove(passenger)
seat = random.choice(all_seats)
all_seats.remove(seat)
confirmed_names.append(passenger)
confirmed_seats.append(seat)

waiting_list = passengers

print("Confirmed:", confirmed_names)
print("Seats:", confirmed_seats)
print("Waiting List: WL1", waiting_list[0], "| WL2", waiting_list[1])

want_cancellation = input("Enter confirmed passenger name for cancellation: ")

if want_cancellation in confirmed_names:
    index = confirmed_names.index(want_cancellation)
    cancelled_seat = confirmed_seats.pop(index)
    confirmed_names.pop(index)
    promoted = waiting_list.pop(0)
    confirmed_names.append(promoted)
    confirmed_seats.append(cancelled_seat)
    print(want_cancellation, "cancelled. Seat", cancelled_seat, "given to", promoted)
else:
    print("Error: name is not in confirmed list. No promotion.")

print("\nFinal Chart")
print("Confirmed:", confirmed_names)
print("Seats:", confirmed_seats)
print("Waiting List:", waiting_list)
print("Vacant Seats:", all_seats)
