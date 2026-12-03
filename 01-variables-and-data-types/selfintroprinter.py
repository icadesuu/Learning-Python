print ("━━━ Self-Intro Printer ━━━")

name = str(input("What is your name?: "))
age = int(input("What is your age?: "))
city = str(input("What city do you live in?: "))
employed = str(input("Are you employed? (yes/no): "))

print("••••••••••••••••••••••••••••••••••••••••••••••••••••••••••••")

print(f"Hello! My name is {name}. I am {age} years old and I live in {city} City.")

if employed.lower() == "yes":
    print(f"I am currently employed.")
elif employed.lower() == "no":
    print(f"I am currently unemployed.")

print()