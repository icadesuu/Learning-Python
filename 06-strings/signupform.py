print("━━━ Sign up Form ━━━")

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
    username = input("Username: ").strip()
    if len(username) > 30:
        print("Your username can't be more than 30 characters.")
    elif len(username) < 5:
        print("Your username should be 5 characters or more.")
    elif " " in username:
        print("Your username can't contain spaces.")
    else:
        break

while True:
    email_address = input("Email address: ").strip().lower()
    if " " in email_address:
        print("Your email address can't contain spaces.")
    elif not email_address.endswith(("@gmail.com", "@outlook.com", "@yahoo.com")):
        print("Your email address should end with @gmail.com, @outlook.com, or @yahoo.com.")
    else:
        break

while True:
    password = input("Password: ")
    if len(password) < 8:
        print("Your password should contain at least 8 characters.")
    elif not any(ch.isdigit() for ch in password):
        print("Your password should contain at least one number.")
    elif all(ch.isalnum() for ch in password):
        print("Your password should contain at least 1 special character.")
    else:
        break

while True:
    terms_and_conditions = input("Do you agree to the Terms and Conditions? Y/N: ").strip().upper()
    if terms_and_conditions == "Y":
        break
    elif terms_and_conditions == "N":
        print("You need to agree with the Terms and Conditions.")
    elif terms_and_conditions == "":
        print("Terms and Conditions shouldn't be empty.")
    else:
        print("Please type Y or N.")

print(f"Welcome, {username}!")