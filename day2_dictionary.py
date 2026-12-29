employee = {
    "name": "Manisha",
    "age": 24,
    "department": "IT",
    "salary": 25000
}
print(employee)

#creating dictionaries
#Using the dict() constructor
student = dict(name="manisha", age=22, course="Python")
print(student)

#Accessing dictionary elements
print(employee["name"])
print(employee["age"])
#Using get()
print(employee.get("department"))
print(employee.get("salary"))#none

#Adding elements
employee = {
    "name": "Manisha",
    "age": 24
}
employee["department"] = "IT"
employee["salary"] = 25000
print(employee)

#updating elements
employee = {
    "name":"manisha",
    "salary":25000
}
employee["salary"] = 35000
print(employee)

employee.update({
    "salary":45000,
    "department":"AI",
    "designation":"AI Engineer"
})
print(employee)


