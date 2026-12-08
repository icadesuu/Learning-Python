print("━━━ Student Enrollment Fee Calculator ━━━")

# Use while True to ask for input for name with validation.
while True:
    name = input("Enter student name: ").strip()
    if name and name.replace(" ", "").isalpha():
        break
    print("Name must contain letters and spaces only, and cannot be blank.")

# Use while True to ask for input for age with validation. (Age must be between 15 and 60)
while True:
    try:
        age = int(input("Enter age: "))
        if 15 <= age <= 60:
            break
        print("Age must be between 15 and 60.")
    except ValueError:
        print("Invalid input. Please enter a whole number.")

# Use while True to ask for input for units with validation. (Units must be between 1 and 30)
while True:
    try:
        units = int(input("Enter number of units: "))
        if 1 <= units <= 30:
            break
        print("Units must be between 1 and 30.")
    except ValueError:
        print("Invalid input. Please enter a whole number.")

# Use while True to ask for input for average grade with validation. (Average grade must be between 1.0 and 5.0)
while True:
    try:
        average_grade = float(input("Enter average grade (1.0-5.0): "))
        if 1.0 <= average_grade <= 5.0:
            break
        print("Average grade must be between 1.0 and 5.0.")
    except ValueError:
        print("Invalid input. Please enter a number.")

# Use while True to ask for input for scholar status with validation. (Answer must be 'yes' or 'no')
while True:
    answer = input("Is the student a scholar? (yes/no): ").strip().lower()
    if answer in ("yes", "no"):
        is_scholar = (answer == "yes")
        break
    print("Please type 'yes' or 'no'.")

# Use if elif else to compute the units, discount, total, and monthly payment.
subtotal = units * 1500 + 3500

if average_grade <= 1.25:
    discount_rate = 20
elif average_grade <= 1.75:
    discount_rate = 10
elif average_grade <= 2.25:
    discount_rate = 5
else:
    discount_rate = 0

if is_scholar:
    discount_rate += 10

discount = subtotal * discount_rate / 100
total = subtotal - discount
monthly = round(total / 4, 2)

# Use if elif else to compute the student's standing based on average grade.
if average_grade <= 1.75:
    standing = "President's Lister"
elif average_grade <= 3.0:
    standing = "Dean's Lister"
else:
    standing = "Regular Student"

# Printing the summary of the student's enrollment fee and standing.
print("\n━━━ Summary ━━━")
print(f"Name:         {name}")
print(f"Units:        {units}")
print(f"Subtotal:     ₱{subtotal:,.2f}")
print(f"Discount:     {discount_rate}% (₱{discount:,.2f})")
print(f"Total:        ₱{total:,.2f}")
print(f"Monthly (x4): ₱{monthly:,.2f}")
print(f"Standing:     {standing}")
if units > 24:
    print("Warning: Overload, Needs approval.")

# Printing of the data types
print("\n━━━ Data Types ━━━")
for label, value in [("name", name), ("age", age), ("units", units),
                     ("average_grade", average_grade), ("is_scholar", is_scholar)]:
    print(f"{label}: {type(value).__name__}")