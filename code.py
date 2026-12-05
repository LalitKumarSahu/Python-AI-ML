# print is a fxn, \n - used for next line

print("hello world") 
print("hello world", "with python") 
print("hello \n world", "with python") 

# variable - container to store data 
# name = value -> var name ko identifires bolte hai
# case senstive -> upper and lower are diffrent

name = "Lalit"
age = 21
PI = 3.14
num = 2
isPrime = True
number = None
print("my name is: ", name)

# Data types - Integer, String, Float, Boolean, None

print(type(age))
print(type(name))
print(type(PI))
print(type(isPrime))
print(type(number))

# keyword - reserved words(fixed in py)
# style Guide - snake_case, camelCase, PascalCase

total_price = 100
full_name = "Lalit Kumar"

# WAP to Calc the sume of 2 number

a = 5
b = 10
sum = a + b
print("Sum of a + b : ", sum)

# Operators

# Arithmetic -> +, -, *, / , %, **
# Relational/Comparison - >, >=, <, <=, ==, !=
# Assignment -> =, +=, -=, *=, /=
# Logical - not, and, or


# operator Precedence -> (),  **,  *,/,%,  +,-,  Rln op, not and,or

# type conversion - 1(type conversion auto)implicit, 2(casting )explicit

# user input - input()

a = input("enter value of a:")
print(a)

a = int(input("enter value of a:"))
b = int(input("enter value of b:"))

sum = a + b
print(sum)

avg = (a + b)/2

print("avg of 2 number:", avg)

# codn statement

age = int(input("enter age :"))

if age >= 18:
  print("You can vote")
  print("you can drive")

else:  
  print("you can't vote")

color = input("enter color :")

if color == "red":
  print("stop")
elif color == "green":
  print("go")
elif color == "yellow":  
  print("look")
else: 
  print("Wrong color for trafic light")

col = input("enter color name:")

match col:
  case "Green":
    print("GO")
  case "Yellow":
    print("Look")
  case "Red":
    print("Stop")    
  case _:
    print("Wrong color!")  
    
     
