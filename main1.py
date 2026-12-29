import csv
employees = [
    ["id","name","department"],
    [101,"Manisha","IT"],
    [102,"jagadhi","HR"],
    ["mahi",103,"sales"]
]

with open("employees.csv","w",newline="") as file:
    writers = csv.writer(file)
    writers.writerows(employees)
    print("Sucessful saved")

   

with open("employees.csv","r",newline="") as file:
    reade = csv.reader(file)
    for row in reade:
        print(row) 

with open("employees.csv", "r", newline="") as file:
    reade = csv.DictReader(file)
    for employee in reade:
        print(employee["name"],end=" ")
        print(employee["department"])
        print(type(employees))



employees = [
    
    {"id":104, "name":"sravani","department":"dev"}
]
with open("employees.csv", "w", newline="") as file:
    writer = csv.DictWriter(
        file,
        fieldnames=["name", "id", "department"]
    )
    writer.writeheader()
    writer.writerows(employees)
    print(type(employees))


    








     






