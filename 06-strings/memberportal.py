print ("━━━ Member Portal ━━━")

while True:
    first_name = input("First Name: ").strip()
    if first_name == "":
        print("Your first name can't be empty.")
    elif len(first_name) > 20:
        print("Your first name can't be more than 20 characters.")
    elif " " in first_name:
        print("Your first name can't contain spaces.")
    else:
        break

while True:
    last_name = input("Last Name: ").strip()
    if last_name == "":
        print("Your last name can't be empty.")
    elif len(last_name) > 30:
        print("Your last name can't be more than 30 characters.")
    elif " " in last_name:
        print("Your last name can't contain spaces.")
    else:
        break

while True:
    age = int(input("What is your age?: "))
    if age >= 18 and 59:
        print ("Status: Adult")
    elif age <= 17:
        print("Status: Child")
        print("Sorry but you are still a child.")
        break
    else:
        print ("Status: Senior")

while True:
    monthly_budget = float(input("What is your monthly budget?: "))
    





