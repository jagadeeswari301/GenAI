# Create and write
file = open("student.txt", 'w')
file.write("student_name:Manisha\n")
file.close()

# Append
file = open("student.txt", 'a')
file.write("student_rollNo:10001")
file.close()

# Read
file = open("student.txt", 'r')
content = file.read()
print(content)
file.close()

with open("D:/GenAI_Training/test.txt", "w") as file:
    file.write("Hello Manisha")
print("File created successfully!")




