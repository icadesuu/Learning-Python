# Python notes

# ──── Variables and Data Types ────
name = "Angel"          # str() - string of characters
age = 22                # int() - whole number
height = 1.47           # float() - decimal numbers
employed = False        # bool() - true or false

print (f"User {name} is age {age} years old and {height}m in height. Employed: {employed}")

# ──── Arithmetic Operators ────
a = 1
b = 2
c = 3
d = 4

print (a + d)           # + Addition
print (c - a)           # - Subtraction
print (b * c)           # * Multiplication
print (d / b)           # / Division - always return a float

print (b % a)           # % Modulo - retunrs the remainder
print (a ** d)           # ** Exponentiation - power
print (d // c)           # // Floor Division - Rounds down to nearest integer

# ──── Type Casting ──── 
food = "Takoyaki"          
pieces = 8                
food_rate = 4.97          
cravings = True

type(food) 
type(pieces) 
type(food_rate) 
type(cravings) 

# Implicit Type-Casting
# 1. int + float = float
num_int = 7       # int
num_float = 3.5   # float

result = num_int + num_float    # 7 becomes 7.0 automatically
print(result)                   # Output: 10.5
print(type(result))             # Output: <class 'float'>

# 2. bool + int = int
flag = True       # bool
count = 5         # int

total = flag + count            # True becomes 1 automatically
print(total)                    # Output: 6
print(type(total))              # Output: <class 'int'>

# 3. float + complex = complex
a = 4.5                         # float
b = 2 + 3j                      # complex

c = a + b                       # 4.5 becomes 4.5 + 0j
print(c)                        # Output: (6.5+3j)
print(type(c))                  # Output: <class 'complex'>

# 4. standard division operator
result = 10 / 5
print(result)                   # Output: 2.0
print(type(result))             # Output: <class 'float'>


# Explicit Type-Casting
# 1. To str()
str(10)                         # int to str Output: "10"
str(5.0)                        # float to str Output: "5.0"
str(False)                      # bool to str Output: "0"

# 2. To int()
int("100")                      # str to int Output: 100
int(3.14)                       # float to int Output: 3
int(True)                       # bool to int Output: 1

# 3. To float()
float("1.47")                   # str to float Output: 1.47
float(99)                       # int to float Output: 99.0
float(True)                     # bool to float Output: 1.0

# 4. To bool()
bool("Sage")                    # str to bool Output: True
bool("")                        # str to bool Output: False
bool(1)                         # int to bool Output: True
bool(0)                         # float to bool Output: False
bool([])                        # float to bool Output: False

# ──── Concatenation ────
# + Operator - for 2-3 strings
first = "Hello"
second = "World"
result = first + " " + second           # "Hello World"

# f string - for mixing variables
name = "Alex"
age = 25
result = f"{name} is {age} years old."  # "Alex is 25 years old."

# .join method - for lists and loops
words = ["Python", "is", "cool"]
result = " ".join(words)                # "Python is cool"


# ──── If Else Elif Statements ────
age = 22

if age < 13:
    print("Child")
elif age < 20:
    print("Teen")
elif age < 60:
    print("Adult")
else:
    print("Senior")

# ──── Logical Operators ────
# And - both True
# Or - one of them is True
# Not - True becomes False, False becomes True

# AND Table
# True and False - True
# True and False - True
# True and False - True
# True and False - True



# ──── Conditional Expressions ──── 


