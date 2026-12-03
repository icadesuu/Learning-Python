print ("━━━ Name Printer ━━━")

first = input("Enter your first name: ")
last = input("Enter your last name: ")

first, last = last, first

print()
print(f"Normal order: {last} {first}")
print(f"Swapped order: {first} {last}")