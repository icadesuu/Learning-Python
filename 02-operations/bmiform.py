print ("━━━ BMI Form ━━━")

name = str(input("What is your name?: "))
age = int(input("What is your age?: "))

weight = float(input("What is your weight in kg?: "))
height = float(input("What is your height in meters?: "))

bmi = weight / (height ** 2) 

print("••••••••••••••••••••••••••••••••••••••••••••••••••••••••••••")

if age > 20:
    if bmi < 18.5:
        print(f"{name}, your BMI is {bmi:.2f}, which means you are underweight.")
    elif bmi >= 18.5 and bmi < 25:
        print(f"{name}, your BMI is {bmi:.2f}, which means you are normal weight.")
    elif bmi >= 25 and bmi < 30:
        print(f"{name}, your BMI is {bmi:.2f}, which means you are overweight.")
    else:
        print(f"{name}, your BMI is {bmi:.2f}, which means you are obese.")

if age <= 20:
    if bmi < 18.5:
        print(f"{name}, your BMI is {bmi:.2f}, which means you are underweight.")
    elif bmi >= 18.5 and bmi < 25:
        print(f"{name}, your BMI is {bmi:.2f}, which means you are normal weight.")
    elif bmi >= 25 and bmi < 30:
        print(f"{name}, your BMI is {bmi:.2f}, which means you are overweight.")
    else:
        print(f"{name}, your BMI is {bmi:.2f}, which means you are obese.")

print()