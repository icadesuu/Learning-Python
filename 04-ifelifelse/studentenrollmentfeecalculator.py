print("━━━ Student Enrollment Fee Calculator ━━━")

name = str(input("Enter your name: "))
age = int(input("Enter your age: "))
units = int(input("Enter the number of units you are enrolling in: "))
average_grade = float(input("Enter your average grade: "))
is_scholar = str(input("Are you a scholar? (y/n): "))

print("━━━ Summary ━━━")
print (f"Name: {name}   ")
print (f"Units: {units}")
print (f"Subtotal: ${units * 100:.2f}")
print (f"Discount: ${units * 100 * 0.2:.2f}")
print (f"Total: ${units * 100 - (units * 100 * 0.2):.2f}")
print (f"Monthly Payment: ${(units * 100 - (units * 100 * 0.2)) / 3:.2f}")
print (f"Standing: {honor}")



