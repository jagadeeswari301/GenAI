numbers = {10,20,30}
print(numbers)
print(type(numbers))
numbers = {10,20,30,10}#automatically removes duplicates
print(numbers)
#using set() constructor
numbers = set([10,20,30])
print(numbers)
num = set[30,40]
data = {10, 20,num}
print(data)

#add
skills = {"Python", "SQL"}
skills.add("GenAI")
print(skills)

#update
skills = {"Python", "SQL"}
skills.update(["Java", "React", "GenAI"])
print(skills)

skills = set(input())

#remove
skills = {"Python", "Java", "SQL"}
skills.remove("Java")
print(skills)

#set operations
A = {1, 2, 3, 4}
B = {3, 4, 5, 6}
print(A.union(B))
print(A | B)
print(A.intersection(B))
print(A&B)
print(A.difference(B))
print(A-B)
print(B-A)
print(A.symmetric_difference(B))
print(A^B)



