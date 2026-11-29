print("======Options======")
print("1. Square")
print("2. Circle")
print("3. Rectangle")
choice=int(input("Enter your choice: "))
if choice <= 0:
  print("invalid input")
elif choice == 1:
  side = float(input("Enter side: "))
  print("Area: ", side * side)
  print("Perimeter: ", 4 * side)
elif choice == 2:
  radius = float(input("Enter radius: "))
  print("Area: ", 3.14 * radius * radius)
  print("Perimeter: ", 2 * radius * 3.14)
elif choice == 3:
  length = float(input("Enter length: "))
  breadth = float(input("Enter breadth: "))
  print("Area: ", length * breadth)
  print("Perimeter: ", 2 * (length * breadth))
else:
  print("Input a number between 1-3")
