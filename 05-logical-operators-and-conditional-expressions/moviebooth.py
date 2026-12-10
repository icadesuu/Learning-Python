print("━━━ Welcome to MCinema🎬! Please select a movie from the list below: ━━━")
print("1. Five Nights at Freddy's ────────────────────")
print("2. Insidious ──────────────────────────────────")
print("3. Little Rascals ─────────────────────────────")
print("4. Obsession ──────────────────────────────────")
print("5. The Conjuring ──────────────────────────────")

print()
movie = input("Enter the number of the movie you want to watch: ")
tickets = int(input("Enter the number of tickets you want to purchase: "))
age = int(input("Enter your age: "))

if age <= 5:
    ticket_price = 0
elif age >= 5 and age <= 12:
    ticket_price = 150
elif age >= 13 and age <= 59:
    ticket_price = 300
elif age >= 60:
    ticket_price = 180

student = input("Are you a student? (yes/no): ").strip().lower()

if student == "yes":
    ticket_price = 220
else:
    ticket_price = ticket_price

day = input("Enter what day you want to watch the movie (e.g. Monday, Tuesday, etc.): ")

if day == "Wednesday":
    ticket_price = ticket_price - 50
elif day == "Saturday" or day == "Sunday":
    if age >= 13 and age <= 59:
        ticket_price = ticket_price - 40
else:
    ticket_price = ticket_price

print()
print (f"Age: {age}")
print (f"Student Discount: {student}")
print (f"Day: {day}")
print (f"→ Your ticket price is ₱{ticket_price}.")
print()






