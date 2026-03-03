# This is my first python program
print("Hello World")
print("Hello World")

# Variable = A container for a value (String, Integer, Float, booleam)
#             A Variable behave as if it was the value it contains


# So these are strings a series of character
first_name = "benny"
food = "dosa"
email = "user@new.com"

print(f"hello, my name is  {first_name}")
print(f"my favorite food is {food}")
print(f"my email is {email}")


# Integers
age = 25
quantity = 3
num_of_students = 30

print(f"you are {age} year old")
print(f" You are buy {quantity} students ")
print(f" You are {num_of_students} students")

# float is a number

price = 10.99
gpa = 3.9
distance = 5.9


print(f"The price is ${price}")
print(f"Your gpa is: {gpa}")
print(f"You run a distance of: {distance}KM")


#Boolean true or false


is_student = True
for_sale = True
is_online = True

if is_student:
    print("You are a student")
else:
    print("You are not a student")

if for_sale:
    print("Is that item for sale")
else:
    print("Is that item not for sales")

if is_online:
    print("are you online")
else:
    print("are you offline")


#Home Work

user_name = "Bennet"
year = 2024
pi = 3.14
is_admin = True

print(f"my name is {user_name}")
print(f"current year is {year}")
print(f"pi number start with {pi}")

if is_admin:
   print("i am admin")
else:
   print("I am not admin")

# Typecasting = the process of converting a variable from one data type to another.
#                     str(), int(), float(), bool()

name = "bennet"
age = 95
gpa = 3.6
is_student = True



print(type(name))
print(type(age))
print(type(gpa))
print(type(is_student))

#                     str(), int(), float(), bool()
# using this above type cast function we can convert it from one data type to another.
# here is how to do it

gpa = int(gpa)
print(gpa)

age = str(age)
print(age)

age += "1"
print(age)

name = bool(name)
print (name)

# input() = A function that prompts the user to enter data
#                Return the entered Data as a string

name = input("What is you name?: ")
print(f"Hello {name}!")
print(f"Happy Birthday {name}")
age = int(input("How old are you?:"))
age = age + 1
print(f"You are {age} years old")



# 1st exercise 1 rectangle area calculate

length = float(input("Enter the length: "))
Width = float(input("Enter the width: "))
area = length * Width


print(f"The area is: {area}cm²")

# 2nd Exercise shopping card



item = input("what type of item you like to buy?: ")
price = float(input("what is the price? :"))
quantity = int(input("How many would you like?: "))
total = price * quantity

print(f"you have bought {quantity} x {item}/s")
print(f"your total is: {total}")

# Madlibs game
# word game where you create a story
#by filling in blanks with random words

adjective1 = input("Enter an adjective (description): ")
noun1 = input("Enter a noun (person, place, thing): ")
adjective2 = input("Enter an adjective (description): ")
verb1 = input("Enter a verb ending with 'ing' ")
adjective3 = input("Enter an adjective (description): ")

print(f"Today I went to play {adjective1} game.")
print(f"It was a crowded place, where I saw a {noun1} ")
print(f"{noun1} was having {adjective2} and {verb1}")
print(f"i was {adjective3}!")




