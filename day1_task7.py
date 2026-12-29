# Vcompany wants an AI employee support chatbot that accepts multiple queries, validates them, classifies them into departments, manages tokn consumption and generates a final session report.
daily_token_limit = 5000
tokens_per_request = 1000
Remaining_tokens = daily_token_limit
Total_tokens = 0
total_requests = 0
approved_requests = 0
rejected_requests = 0
it_requests = 0
hr_requests = 0
payroll_requests = 0
general_requests = 0

print("=" * 40)
print("EMPLOYEE AI CHATBOT".center(40))
print("=" * 40)

while True:
    query = input("Enter query:")
    lowercase_query = query.lower().strip()
    if lowercase_query == "exit":
        break
    total_requests += 1
    if not lowercase_query:
        rejected_requests += 1
        print("Request Status: Rejected - Empty query")
        continue
    if Remaining_tokens >= tokens_per_request:
        status = "Approved"
        approved_requests += 1
        Total_tokens += tokens_per_request
        Remaining_tokens -= tokens_per_request
        print(f"Request Status: {status}")
        if "password" in lowercase_query or "laptop" in lowercase_query:
                department = "IT Support"
                it_requests = it_requests+1
        elif "salary" in lowercase_query or "payslip" in lowercase_query:
                department ="payroll" 
                payroll_requests += 1
        elif "leave" in lowercase_query or "promotion" in lowercase_query:
                department = "HR" 
                hr_requests += 1 
        else:
                department = "General support"  
                general_requests += 1
        print(f"Department:{department}")
        print(f"Remaing Tokens:{Remaining_tokens}")   
    else:
      rejected_requests += 1
      print("Request Status: Rejected - Insufficient tokens")
      break
if total_requests > 0:
      approved_percentage = (approved_requests/total_requests)*100
else:
      approved_percentage = 0

print("="*40)
print("AI SESSION REPORT")
print("="*40)
print(f"Total Request:{total_requests}")
print(f"Approved Requests:{approved_requests}")
print(f"Rejected Requests:{rejected_requests}")
print()
print(f"IT Requests:{it_requests}")
print(f"HR requests:{hr_requests}")
print(f"Payroll Requests:{payroll_requests}")
print(f"General Requests:{general_requests}")
print() 
print(f"Total Tokens Consumed:{daily_token_limit}")
print(f"Remaining Token:{Remaining_tokens}")
print(f"Approval Percentage:{approved_percentage:.2f}")
print("="*40)   
    
      

    
      
   
             

