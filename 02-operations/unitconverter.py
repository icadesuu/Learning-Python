print ("━━━ Unit Converter ━━━")

conversion_type = input("What type of conversion would you like to perform? (length, weight, temperature): ").lower()

if conversion_type == "length":
    length_conversion = input("Would you like to convert from meters to feet or feet to meters? (m2f/f2m): ").lower()
    if length_conversion == "m2f":
        meters = float(input("Enter the length in meters: "))
        feet = meters * 3.28084
        print()
        print(f"{meters} meters is equal to {feet:.2f} feet.")
    elif length_conversion == "f2m":
        feet = float(input("Enter the length in feet: "))
        meters = feet / 3.28084
        print()
        print(f"{feet} feet is equal to {meters:.2f} meters.")
    else:
        print()
        print("Invalid conversion type for length.") 

if conversion_type == "weight":
    weight_conversion = input("Would you like to convert from kilograms to pounds or pounds to kilograms? (kg2lb/lb2kg): ").lower()
    if weight_conversion == "kg2lb":
        kilograms = float(input("Enter the weight in kilograms: "))
        pounds = kilograms * 2.20462
        print()
        print(f"{kilograms} kilograms is equal to {pounds:.2f} pounds.")
    elif weight_conversion == "lb2kg":
        pounds = float(input("Enter the weight in pounds: "))
        kilograms = pounds / 2.20462
        print()
        print(f"{pounds} pounds is equal to {kilograms:.2f} kilograms.")
    else:
        print()
        print("Invalid conversion type for weight.")
        
if conversion_type == "temperature":
    temperature_conversion = input("Would you like to convert from Celsius to Fahrenheit or Fahrenheit to Celsius? (c2f/f2c): ").lower()
    if temperature_conversion == "c2f":
        celsius = float(input("Enter the temperature in Celsius: "))
        fahrenheit = (celsius * 9/5) + 32
        print()
        print(f"{celsius}°C is equal to {fahrenheit:.2f}°F.")
    elif temperature_conversion == "f2c":
        fahrenheit = float(input("Enter the temperature in Fahrenheit: "))
        celsius = (fahrenheit - 32) * 5/9
        print()
        print(f"{fahrenheit}°F is equal to {celsius:.2f}°C.")
    else:
        print()
        print("Invalid conversion type for temperature.")

if conversion_type not in ["length", "weight", "temperature"]:
    print()
    print("Invalid conversion type. Please choose from length, weight, or temperature.")