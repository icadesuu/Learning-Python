print("━━━ Welcome to MCinema🎬! Please select a movie from the list below: ━━━")
print("1. Five Nights at Freddy's ────────────────────")
print("2. Insidious ──────────────────────────────────")
print("3. Little Rascals ─────────────────────────────")
print("4. Obsession ──────────────────────────────────")
print("5. The Conjuring ──────────────────────────────")

print()
movie = input("Enter the number of the movie you want to watch: ").strip()
tickets = int(input("Enter the number of tickets you want to purchase: "))
age = int(input("Enter your age: "))
student = input("Are you a student? (yes/no): ").strip().lower()
day = input("Enter what day you want to watch the movie (e.g. Monday, Tuesday, etc.): ").strip().lower()

movies = {
    "1": "Five Nights at Freddy's",
    "2": "Insidious",
    "3": "Little Rascals",
    "4": "Obsession",
    "5": "The Conjuring",
}
movie_title = movies.get(movie, "Unknown movie")

#Ticket price by age only
if age < 5:
    ticket_price = 0
elif age <= 12:
    ticket_price = 150
elif age <= 59:
    ticket_price = 300
else:
    ticket_price = 180

is_adult = not (age < 13 or age >= 60)

#Student discount for the 13-59 year olds
if is_adult and student == "yes":
    ticket_price = 220

# Wednesday discount but not free on tickets
if day == "wednesday" and ticket_price > 0:
    ticket_price = ticket_price - 50

# Weekend surcharge (and & or conditional expressions)
is_weekend = day == "saturday" or day == "sunday"
surcharge = 40 if is_weekend and is_adult else 0
ticket_price = ticket_price + surcharge

total_price = ticket_price * tickets

#Printing of final output
print()
print(f"Movie: {movie_title}")
print(f"Age: {age}")
print(f"Student: {student}")
print(f"Day: {day}")
print(f"Price per ticket: ₱{ticket_price}")
print(f"→ Your total for {tickets} ticket(s) is ₱{total_price}.")
print()