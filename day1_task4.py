Daily_token_limit = int(input("Daily Token Limit: "))
input_tokens_consumed = int(input("nput tokens consumed: "))
Output_tokens_consumed = int(input("Output tokens consumed: "))
Tokens_required_for_next_request = int(input("Tokens required for next request: "))
Account_active = input('Account active(yes/no): ').lower() == 'yes'
Requested_allowed = input('Requested allowed(yes/no): ').lower() == 'yes'
Total_tokens = input_tokens_consumed + Output_tokens_consumed
Remaining_tokens = Daily_token_limit - Total_tokens
Usage_percentage = (Total_tokens / Daily_token_limit) * 100
sufficient_tokens = Remaining_tokens >= Tokens_required_for_next_request
limited_exceeded = Total_tokens >= Daily_token_limit
print('='*40)
print('\tAI TOKEN USAGE REPORT')
print('='*40)
print("Daily Token Limit",Daily_token_limit)
print("Total Tokens Used:",Total_tokens)
print("Remaining Tokens:",Remaining_tokens)
print("Usage Percentage:",Usage_percentage)
print('\n')
print("Account Active",Account_active)
print("Sufficient Tokens:",sufficient_tokens)
print("Request Allowed:",Requested_allowed)
print("Limit Exceeded:",limited_exceeded)
print("="*40)



