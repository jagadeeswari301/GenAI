#if age >= 18 syntax error
# print("Eligible")

#Runtime Error
# a = 10
# b = 0
# print(a / b)
#ZeroDivisionError: division by zero

#Logical Error
price = 100
quantity = 5
total = price + quantity
print(total)
#syntax is correct but logic is wrong

#exception
# ZeroDivisionError	Dividing a number by zero
# ValueError	Passing an inappropriate value
# TypeError	Performing an operation on incompatible types
# NameError	Using an undefined variable
# IndexError	Accessing an invalid list index
# KeyError	Accessing a nonexistent dictionary key
# FileNotFoundError	Opening a nonexistent file for reading
# AttributeError	Accessing an unavailable attribute
# ModuleNotFoundError	Importing an unavailable module
# PermissionError	Accessing a resource without permission

#Exception handling keywords
# try:
#     number = int(input("Enter a number"))
#     print(number)
# except ValueError:
#     print("Please enter a valid number")


# try:
#     a = int(input("Enter first number: "))
#     b = int(input("Enter second number: "))
#     print(a / b)
# except ValueError:
#     print("Enter valid numbers.")
# except ZeroDivisionError:
#     print("Cannot divide by zero.")

# try:
#     number = int(input("Enter a number: "))
# except ValueError:
#     print("Invalid input")
# else:
#     print("Valid number:", number)
# finally:
#     print("Execution completed")  

# age = int(input("Enter your age: "))
# if age < 18:
#     raise ValueError("Age must be 18 or above")
# print("Registration successful")

try:
    name = input("enter")
    print(name)
except NameError:
    print("name error")   


