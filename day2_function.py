def validate_query(query):
    return bool(query.strip())
def classify_department(query):
    query = query.strip().lower()

    if "password" in query or "laptop" in query or "software" in query:
        return "IT Support"

    elif "leave" in query or "promotion" in query or "attendance" in query:
        return "HR"

    elif "salary" in query or "payslip" in query or "bonus" in query:
        return "Payroll"

    else:
        return "General"


def check_token_availability(remaining_tokens, tokens_required=1000):
    return remaining_tokens >= tokens_required


def calculate_remaining_tokens(remaining_tokens, tokens_used=1000):
    return remaining_tokens - tokens_used


def generate_report(total_requests, approved_requests,
                    rejected_requests, total_tokens,
                    remaining_tokens):

    print("\n========== SESSION REPORT ==========")
    print(f"Total requests: {total_requests}")
    print(f"Approved requests: {approved_requests}")
    print(f"Rejected requests: {rejected_requests}")
    print(f"Total tokens consumed: {total_tokens}")
    print(f"Remaining tokens: {remaining_tokens}")
    print("====================================")


def main():
    daily_token_limit = 5000
    remaining_tokens = daily_token_limit
    token_per_approved_request = 1000
    max_approved_requests = 5
    exit_command = "exit"

    approved_requests = 0
    rejected_requests = 0
    total_requests = 0
    total_tokens = 0

    print("Welcome to Employee AI Support Chatbot")
    print("Type 'exit' to end the session.")

    while True:
        query = input("\nEnter query: ")

        if query.strip().lower() == exit_command:
            break

        total_requests += 1

        if not validate_query(query):
            rejected_requests += 1
            print("Request status: Rejected")
            print("Reason: Empty query")
            continue

        if not check_token_availability(remaining_tokens,token_per_approved_request ):
            rejected_requests += 1
            print("Request status: Rejected")
            print("Reason: Insufficient tokens")
            continue

        if approved_requests >= max_approved_requests:
            rejected_requests += 1
            print("Request status: Rejected")
            print("Reason: Maximum request limit reached")
            continue

        department = classify_department(query)

        remaining_tokens = calculate_remaining_tokens(
            remaining_tokens,
            token_per_approved_request
        )

        approved_requests += 1
        total_tokens += token_per_approved_request

        print("Request status: Approved")
        print(f"Department: {department}")
        print(f"Remaining tokens: {remaining_tokens}")

    generate_report(
        total_requests,
        approved_requests,
        rejected_requests,
        total_tokens,
        remaining_tokens
    )


if __name__ == "__main__":
    main()