from datetime import datetime

current=datetime.now()

print("----------Attendence--------------\n")

print("Current Date & Time: ",current)

print("Day: ", current.day)
print("Month: ", current.month)
print("Year: ", current.year)

print("Date: ", current.date())
print("Time: ", current.time())

print("\n----Formatted----")
print("Date: ", current.strftime("%d-%m-%Y"))
print("Time: ", current.strftime("%H:%M:%S"))