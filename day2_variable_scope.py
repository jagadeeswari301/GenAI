def chatbot():
    message = "Welcome to AI Support"
    print(message)

chatbot()
message = "hii"
print(message)

def calculate_tokens():
    input_tokens = 500
    output_tokens = 300
    total_tokens = input_tokens + output_tokens

    print(total_tokens)

calculate_tokens()

def hr_chatbot():
    tokens = 1000
    print(tokens)

def it_chatbot():
    tokens = 2000
    print(tokens)

hr_chatbot()
it_chatbot()

daily_token_limit = 5000

def hr_chatbot():
    print(daily_token_limit)

def it_chatbot():
    print(daily_token_limit)

hr_chatbot()
it_chatbot()
print(daily_token_limit)


tokens = 5000

def chatbot():
    tokens = 1000
    print("Inside function:", tokens)

chatbot()

print("Outside function:", tokens)

#The global keyword
approved_requests = 0

def approve_request():
    approved_requests += 1

result = approve_request()
print(result)


# we use the global scope
approved_requests = 0

def approve_request():
    global approved_requests
    approved_requests += 1

approve_request()

print(approved_requests)

#Using parameters and return values
def approve_request(approved_requests):
    return approved_requests + 1

approved_requests = 0

approved_requests = approve_request(approved_requests)
approved_requests = approve_request(approved_requests)

print(approved_requests)

#Enclosing scope occurs when a function is defined inside another function.This is also called a nested function.
def chatbot():
    model_name = "GPT"

    def generate_response():
        print(model_name)

    generate_response()

chatbot()

#The nonlocal keyword allows an inner function to modify a variable belonging to an enclosing function.
def chatbot():
    tokens = 5000

    def consume_tokens():
        tokens -= 1000

    consume_tokens()

chatbot() #it gives an unboundlocalerror

#With nonlocal
def chatbot():
    tokens = 5000

    def consume_tokens():
        nonlocal tokens
        tokens -= 1000

    consume_tokens()
    consume_tokens()

    print(tokens)

chatbot()

#Built-in scope Python provides predefined functions and names that are available without importing modules.


