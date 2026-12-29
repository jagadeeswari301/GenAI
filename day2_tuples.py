#A tuple is a built-in data type in Python used to store multiple values in a single variable. Tuples are similar to lists, but the main difference is that tuples are immutable, meaning you cannot modify their elements after creation.
#Creating a tuple
employees = ("manisha","jagadhi")
print(employees)
print(type(employees))

# Empty tuple
a = ()

# Integer tuple
b = (10, 20, 30)

# String tuple
c = ("Python", "Java", "SQL")

# Mixed data types
d = ("Manisha", 24, 25000.50, True)

# Duplicate values
e = (10, 20, 10, 30)

# Without parentheses
f = 10, 20, 30

# Nested tuple
g = ((10, 20), (30, 40))

#Single-element tuple
x = (10)
y = (10,)
print(type(x))
print(type(y))

#tuple indexing
employees = ("Manisha", "jagadhi", "Priya", "mahi", "Anu")
print(employees[0])
print(employees[2])
print(employees[-1])
print(employees[-2])

#tuple slicing
numbers = (10, 20, 30, 40, 50, 60)
print(numbers[1:4])
print(numbers[:3])
print(numbers[2:])
print(numbers[::2])
print(numbers[::-1])

#Tuple immutability-Once a tuple is created, you cannot directly add, remove or modify its elements.
numbers = (10, 20, 30)
numbers[1] = 50
#typeerror
#we have to use new variable 
numbers = (10,20,30)
temp = list(numbers)
temp[1] = 50
numbers = tuple(temp)
print(numbers)

#tuple methods
#count,index
numbers = (10, 20, 10, 30, 10)
print(numbers.count(10))
print(numbers.count(50))
print(numbers.index(10))

#tuple operators
#concatenation
a = (10, 20)
b = (30, 40)
result = a+b
print(result,len(result))
#repetition
a = ("Python",)
print(a * 3)
#Membership operators (in, not in)
departments = ("IT", "HR", "Payroll")
print("HR" in departments)
print("Finance" not in departments)
#return boolen value

#looping through tuples
#using for loop
numbers = (10,20,30,40)
for number in numbers:
    print(number)
#print all tuples items
numbers = (10,20,30,40)
rag = len(numbers)
for i in range(rag):
    print(numbers)  
#while loop
numbers = (1,2,3,4,5)
i = 0
while i<len(numbers):
    print(numbers[i])
    i += 1
#enumerate
numbers = (1,3,5,7,9)
for index, i in enumerate(numbers):
    print(index, i)

#Tuple packing-Assigning multiple values to a single variable is called packing.
numbers = 10,20,30
print(numbers)
print(type(numbers))
#Tuple unpacking-Extracting tuple values into individual variables is called unpacking.
alphnum = ("a",3,4.5,True)
a,b,c,d = alphnum
print(a)
print(b)
print(c)
print(d)
#unpacking
numbers = (10,20,30,40,50)
first, *middle, last = numbers
print(first)
print(middle)
print(last)
#Nested tuples-A tuple inside another tuple is called a nested tuple.
employees = (
    (101, "Manisha", "IT"),
    (102, "Ravi", "HR"),
    (103, "Priya", "Payroll")
)
print(employees[0])
print(employees[0][1])
print(employees[2][2])

for emp_id, name, department in employees:
    print(emp_id, name, department)







      







