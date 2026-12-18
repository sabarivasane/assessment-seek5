def route_question(question):

    question = question.lower()

    policy_keywords = [
        "policy", "leave policy", "salary revision",
        "hr policy", "working hours", "rules"
    ]

    data_keywords = [
        "leave balance", "employee count",
        "how many employees", "department",
        "count employees"
    ]

    has_policy = any(word in question for word in policy_keywords)
    has_data = any(word in question for word in data_keywords)

    if has_policy and has_data:
        return "BOTH (RAG + SQL)"

    elif has_policy:
        return "RAG"

    elif has_data:
        return "SQL TOOL"

    else:
        return "UNKNOWN"


if __name__ == "__main__":

    questions = [
        "What is the company leave policy?",
        "What is employee 101 leave balance?",
        "Explain leave policy and employee 101 leave balance",
        "How many employees are in HR department?",
        "What are the working hours policy?",
        "Explain leave policy and count employees in HR"
    ]

    print("QUESTION ROUTING RESULTS")
    print("-" * 50)

    for i, question in enumerate(questions, 1):
        route = route_question(question)

        print(f"\nQuestion {i}: {question}")
        print(f"Route: {route}")