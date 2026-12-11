print("Welcome to the tip calculator!")
bill = float(input("What was the total bill? $"))
tip = int(input("What percentage tip would you like to give? 10 12 15 "))
people = int(input("How many people to split the bill? "))

tip_for_bill = bill * tip / 100
bill_total = bill + tip_for_bill
total_for_people = bill_total / people
final_total_for_people = round(total_for_people, 2)
print(f"Each person should pay: ${final_total_for_people}")

