print("━━━ Student Enrollment Fee Calculator ━━━")

while True:

    try:
        name = str(input("Enter your name: "))
        if not name.strip():
            print("Name cannot be empty.")
        else:
            break
    except ValueError:
        print("Invalid input. Please enter a valid name.")

    try:
        age = int(input("Enter your age: "))
        if age <= 0 and age < 14:
            print("You are not eligible to enroll.")
        elif age >= 15 and age < 60:
            print("You are eligible to enroll.")
        else:
            break
    except ValueError:
        print("Invalid input. Please enter a whole number.")

    try:
        units = int(input("Enter the number of units you are enrolling in: "))
        if units <= 0:
            print("You must enroll in at least 1 unit.")
        elif units > 30:
            print("You cannot enroll in more than 30 units.")
        else:
            break
    except ValueError:
        print("Invalid input. Please enter a whole number.")

    try:
        average_grade = float(input("Enter your average grade: "))
        if average_grade < 1.0 or average_grade > 5.0:
            print("Average grade must be between 1.0 and 5.0.")
        else:
            break
    except ValueError:
        print("Invalid input. Please enter a decimal number.")

    try: 
        is_scholar = str(input("Are you a scholar? (y/n): "))
        if is_scholar.lower() not in ['y', 'n']:
            print("Please enter 'y' for yes or 'n' for no.")
        else:
            break
    except ValueError:
        print("Invalid input. Please enter 'y' or 'n'.")

print("━━━ Summary ━━━")
print (f"Name: {name}   ")
print (f"Units: {units}")
print (f"Subtotal: ${units * 100:.2f}")
print (f"Discount: ${units * 100 * 0.2:.2f}")
print (f"Total: ${units * 100 - (units * 100 * 0.2):.2f}")
print (f"Monthly Payment: ${(units * 100 - (units * 100 * 0.2)) / 3:.2f}")
print (f"Standing: {is_scholar}")




