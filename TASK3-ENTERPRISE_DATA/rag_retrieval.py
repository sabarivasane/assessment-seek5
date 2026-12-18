from access_control import filter_chunks_by_role


def retrieve_documents(query, documents, user_role):

    # Step 1: Validate and filter documents by role
    authorized_documents = filter_chunks_by_role(
        documents, user_role
    )

    # Step 2: Search only authorized documents
    query_words = query.lower().split()

    results = []

    for document in authorized_documents:

        content = document["content"].lower()

        score = sum(
            1 for word in query_words if word in content
        )

        if score > 0:
            results.append((score, document))

    # Step 3: Return matching documents
    results.sort(key=lambda item: item[0], reverse=True)

    return [document for score, document in results]


if __name__ == "__main__":

    documents = [
        {
            "content": "Company leave policy and annual leave rules",
            "allowed_roles": ["employee", "hr"]
        },
        {
            "content": "Salary revision details and compensation changes",
            "allowed_roles": ["hr"]
        }
    ]

    print("EMPLOYEE QUERY:")
    employee_results = retrieve_documents(
        "salary revision",
        documents,
        "employee"
    )

    print(employee_results)

    print("\nHR QUERY:")
    hr_results = retrieve_documents(
        "salary revision",
        documents,
        "hr"
    )

    print(hr_results)