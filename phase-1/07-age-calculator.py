import datetime as dt
now = dt.datetime.now()

dob=int(input("Enter the year you were born: "))
age = now.year-dob
print(age)
