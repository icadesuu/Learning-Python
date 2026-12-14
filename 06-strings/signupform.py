print("━━━ ShelfControl Sign up Form ━━━")

first_name = input("First Name: ")
last_name = input("Last Name: ")
username = input("Username: ")
email_address = input("Email address: ")
password = input("Password: ")
terms_and_condtions = input("Do you agree to the Terms and Conditions? Y/N: ")

if len(first_name) > 15:
    print("Your first name can't be more than 15 characters.") 
elif len(last_name) > 15:
    print("Your last name can't be more than 15 characters.") 
elif len(username) > 12:
    print("Your username can't be more than 12 characters.") 
elif email_address.find("@gmail.com") == 1:
    print("Your email address should end with @gmail.com")
elif len(password) < 8:
    print("Your password should contain more than 8 characters.")
elif password.find("[!,@,#,$,%,^,&,*,(,),{,}]"):
    print("Your password should contain at least 1 special character.")
elif password.find("[1,2,3,4,5,6,7,8,9,0]"):
    print("Your password should contain at least one number.")
elif terms_and_condtions.strip == "n":
    print("You need to agree with the Terms and Conditions.")
else: 
    print(f"Welcome, {username}! ")
    print()

