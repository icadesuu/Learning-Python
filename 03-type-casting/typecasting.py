a = 5          # int
b = 2.5        # float
c = True       # bool

result1 = a + b     # 5 + 2.5 = 7.5
result2 = a + c     # 5 + True = 5 + 1 = 6 
result3 = b * c     # 2.5 * True = 2.5 * 1 = 2.5
result4 = a / 5     # 5 / 5 = 1.0 

print(result1, type(result1))
print(result2, type(result2))
print(result3, type(result3))
print(result4, type(result4))

print()

print(int("42") + 8)                                    # 42 + 8 = 50
print(str(42) + "8")                                    # "42" + "8" = "428"
print(float("3.14") * 2)                                # 3.14 * 2 = 6.28
print(int(7.9))                                         # 7
print(int(-7.9))                                        # -7
print(bool(0), bool(""), bool("False"), bool([]))        # False False True False 
print(float(5))                                         # 5.0
print(str(True))                                        # "True"

print()

age = input("Enter your age: ")
print("Next year you will be " + str(int(age) + 1)) #adding 1 to the age and converting it back to string for concatenation

print()

price = "100"
quantity = 3
print("Total: " + str(int(price) * quantity))   # converting price to int for multiplication with quantity

print()

score = "85.5"
print(float(score))   # change int to float for decimal representation