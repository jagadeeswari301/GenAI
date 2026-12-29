#A list is a built-in Python data structure used to store multiple values in a single variable.
employees = ["Ravi", "Manisha", "Priya"]
print(employees)

#Creating lists
#Empty list
data = []
data = list()
numbers = [10,20,30]
department = ["IT","HR"]
employee = ["Ravi", 25, 45.6, True]
numbers = [1,1,1,2]

#Using the list() constructor
numbers = list(range(1,5))
print(numbers)

#List indexing
#Indexing is used to access individual elements from a list.
#Python supports two types of indexing:
#- Positive indexing: starts from 0.
#- Negative indexing: starts from -1 at the end.
departments = ["IT", "HR", "Payroll", "Finance", "Admin"]
print(departments[0])
print(departments[2])
print(departments[-1])
print(departments[-2])

#List slicing
#Slicing is used to extract a portion of a list.
numbers = [10,20,3,40,7]
print(numbers[1:4])
print(numbers[::-1])

#Modifying list elements (Mutability)
#Lists are mutable, meaning we can modify elements after creating a list.
employees = ["Ravi", "Priya", "Manisha"]
employees[1] = "Anjali"
print(employees)
#Modifying multiple elements
numbers = [10,20,30,40,50]
numbers[1:3] = [200,300]
print(numbers)

#append()-Adds a single element to the end of a list.
chat_history = []
chat_history.append("what is python")
chat_history.append("what is java")
print(chat_history)
a = []
a.append([10,20])
print(len(a))

#extend()-Adds individual elements from another iterable.
list1 = [10,20]
list2 = [30,40]
list1.extend(list2)
print(list1)

#insert()-Adds an element at a particular index.
numbers = [10,20,30]
numbers.insert(1, 20)
print(numbers)

#remove()-Removes the first occurrence of a specified value.
numbers = [10,20,30,40,50]
numbers.remove(20)
print(numbers)

numbers = [2,5,4,8,9]
if 5 in numbers:
    numbers.remove(5)
print(numbers)

#pop()-Removes an element using its index and returns the removed value.
numbers = [10,40,50,70]
removed_value = numbers.pop(2)
print(removed_value)
print(numbers)

#clear()-Removes all elements from a list.
numbers = [4,5,6,7,89]
numbers.clear()
print(numbers)

#index()-Returns the index of the first occurrence of a value.
numbers = [3,4,5,6,7]
print(numbers.index(4))

#count()-Counts how many times a value occurs.
numbers = [9,0,8,0,7,0]
print(numbers.count(0))

#sort()-Sorts the original list.
numbers = [3,6,5,3,7]
#gives any none print(numbers.sort())
numbers.sort()
print(numbers)
numbers.sort(reverse=True)

#reverse()-Reverses the existing order of elements without sorting them.
numbers = [30, 10, 50, 20]
numbers.reverse()
print(numbers)
print(numbers[::-1])

#copy()-Creates a shallow copy of a list.
original = [1,2,3,4]
duplicate = original.copy()
duplicate.append(5)
print(original)
print(duplicate)





    
