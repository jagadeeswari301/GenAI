# # company is developing an employee AI assistant integrated with HR and IT services. Before processing a request, the system must validate the employee's account, permissions, token balance and query, and then assign the appropriate department.
# # AI Request Validation and Routing System

# employee_name = input("Enter employee name: ").strip()
# account_active = input("Account active (yes/no): ").strip().lower() == "yes"
# has_ai_permission = input("Has AI permission (yes/no): ").strip().lower() == "yes"
# remaining_tokens = int(input("Enter remaining tokens: "))
# required_tokens = int(input("Enter required tokens: "))
# employee_query = input("Enter employee query: ").strip()
# query = employee_query.lower()
# sufficient_tokens = remaining_tokens >= required_tokens
# department = " "
# tokens_consumed = 0
# if not query:
#     status = "Rejected: Empty query"
# elif not account_active:
#     status = "Rejected: Inactive account"
# elif not has_ai_permission:
#     status = "Rejected: Access denied"
# elif not sufficient_tokens:
#     status = "Rejected: Insufficient tokens"
# else:
#     status = "Approved"
#     if "password" in query or "laptop" in query:
#         department = "IT Support"
#     elif "salary" in query or "payslip" in query:
#         department = "Payroll"
#     elif "leave" in query or "promotion" in query:
#         department = "HR"
#     else:
#         department = "General Support"


# remaining_tokens -= required_tokens
# tokens_consumed = required_tokens



# print("=" * 40)
# print("AI REQUEST VALIDATION REPORT".center(40))
# print("=" * 40)

# print(f"Employee: {employee_name}")
# print(f"Account Active: {account_active}")
# print(f"AI Permission: {has_ai_permission}")
# print(f"Query: {employee_query}")
# print(f"Request Status: {status}")
# print(f"Assigned Department: {department}")
# print(f"Tokens Consumed: {tokens_consumed}")
# print(f"Remaining Tokens: {remaining_tokens}")

# print("=" * 40)


# a = [1,2,3,4,5]
# for i in range(1,6):
#     if i%2==0:
#        print(i)

# b = [1,2,3,4,5]
# for i in range(1,6):
#     if i%2!=0:
#         print(i)   


    

    

       
   

