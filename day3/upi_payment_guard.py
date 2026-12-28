# UPI Payment Guard
print("*********************")
print("*********Welcome to our bank******")
payment_amount = float(input("Please enter your payment amount : "))
print("This is your Payment Amount-->",payment_amount)


time = input("Enter Day or Night : ").lower()
print("Time is --> ",time)


type = input("What is receiver type (Known or Unknown) : ").lower()
print("This is your receiver type :",type)


pin_attempt = int(input("How many wrong PIN attempts already used? : "))
print(pin_attempt)






if payment_amount <= 0:print("Invalid amount")
elif pin_attempt >=3 :print('Blocked: too many attempts')
elif payment_amount > 10000 and type == "unknown":print("Blocked : High Risk")
elif payment_amount > 5000 and time == "night":print("Hold: verify again") 
else:print("Payment Allowed")

