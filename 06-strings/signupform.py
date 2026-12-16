print("━━━ ShelfControl Sign up Form ━━━")

first_name = input("First Name: ")
if len(first_name) > 15:
    print("Your first name can't be more than 15 characters.") 
elif not first_name.find(" ") == -1:
    print("Your first name can't contain spaces")

last_name = input("Last Name: ")
if len(last_name) > 15:
    print("Your last name can't be more than 15 characters.") 
elif not last_name.find(" ") == -1:
    print("Your last name can't contain spaces")
 
username = input("Username: ")

if len(username) > 12:
    print("Your username can't be more than 12 characters.")
elif len(username) < 5:
    print("Your username should be 5 characters or more.")
elif not username.find(" ") == -1:
    print("Your username can't contain spaces")

email_address = input("Email address: ")
if email_address.find("@gmail.com") == 1:
    print("Your email address should end with @gmail.com")
elif not email_address.find(" ") == -1:
    print("Your email address can't contain spaces")

password = input("Password: ")
if len(password) < 8:
    print("Your password should contain more than 8 characters.")
elif password.find("[!,@,#,$,%,^,&,*,(,),{,}]"):
    print("Your password should contain at least 1 special character.")
elif password.find("[1,2,3,4,5,6,7,8,9,0]"):
    print("Your password should contain at least one number.")

terms_and_condtions = input("Do you agree to the Terms and Conditions? Y/N: ")
if terms_and_condtions.strip == "n":
    print("You need to agree with the Terms and Conditions.")
elif not terms_and_condtions.find(" ") == -1:
    print("Terms and Conditions shouldn't be empty.")

else: 
    print(f"Welcome, {username}! ")
    print()

