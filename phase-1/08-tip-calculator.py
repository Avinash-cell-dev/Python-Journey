# Tip calculator
total_bill = float(input("Enter total amount: "))
tip_percentage = float(input("Enter tip percentage: "))
number_people = int(input("Enter total no. of people: "))

if total_bill < 0 or tip_percentage < 0 or number_people <= 0:
    print("Invalid Input!")
else:
    tip = (total_bill * tip_percentage) / 100
    total = total_bill + tip
    per_person = total / number_people
    print(f"Tip: {tip:.2f}")
    print(f"Total: {total:.2f}")
    print(f"Per person: {per_person:.2f}")
