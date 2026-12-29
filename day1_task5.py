# name = 'python'
# name = 'j' + name[1:]
# print(name)
# name = ' Python learning '
# print(name.upper())
# print(name.lower())
# print(name.capitalize())
# print(name.title())
# print(name.strip())
# print(name.rstrip())
# print(name.lstrip())
# print(name.replace('learning','learning path'))
# print(name.find('Python'))
# print(name.count('n'))
# print(name.startswith(' Py'))
# print(name.endswith('ng '))
# print(name.index('Python'))
# print(name.isdigit())
# print(name.isalpha())
# print(name.isalnum())
# print(name.isspace())

# services = "HR,IT,Payroll,Finance"
# print(services.split(","))

# services = services.split(",")
# print("|".join(services))

# first_name = "john"
# second_name = "smith"
# full_name = first_name + second_name
# print("name: "+first_name +" "+ second_name)
# print("AI"*3)
# print(len(full_name))
# print(f"welcome {full_name}")


# company is developing an AI-powered employee support chatbot. Before processing the employee's query, the application needs to analyze the text.

query = input("Enter query")
cleaned_query = query.strip()
lower_case_query = cleaned_query.lower()
words = lower_case_query.split()
print("\n")
print("=" * 40)
print("AI PROMPT ANALYZER".center(40))
print("=" * 40)
print(f"Cleaned Query:\t {cleaned_query}")
print(f"Lowercase Qery:\t {lower_case_query}")
print(f"Character count:\t {len(lower_case_query)}")
print(f"Word Count:\t {len(words)}")
print(f"First word:\t {words[0]}")
print(f"Last Word:\t {words[-1]}")
print(f"Contains Password:\t {"password" in lower_case_query}")
print(f"Contains Payroll:\t {"payroll" in lower_case_query}")
print(f"Replaced Query:\t {lower_case_query.replace("password","credentials")}")
print(f"Reversed Query:\t {lower_case_query[::-1]}")
print()
print("="*40)
