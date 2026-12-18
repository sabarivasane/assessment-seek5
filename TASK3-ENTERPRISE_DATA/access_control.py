# Role-Based Access Control (RBAC)

ALLOWED_ROLES = ["employee", "hr"]


def can_access_document(user_role, document):

    if user_role not in ALLOWED_ROLES:
        return False

    allowed_roles = document.get("allowed_roles", [])

    if not isinstance(allowed_roles, list):
        return False

    return user_role in allowed_roles


def filter_chunks_by_role(chunks, user_role):

    if user_role not in ALLOWED_ROLES:
        raise ValueError("Invalid user role")

    accessible_chunks = []

    for chunk in chunks:

        if can_access_document(user_role, chunk):
            accessible_chunks.append(chunk)

    return accessible_chunks


# Security Testing
if __name__ == "__main__":

    documents = [
        {
            "content": "Company leave policy",
            "allowed_roles": ["employee", "hr"]
        },
        {
            "content": "Salary revision details",
            "allowed_roles": ["hr"]
        }
    ]

    print("EMPLOYEE ACCESS:")
    employee_results = filter_chunks_by_role(documents, "employee")

    for doc in employee_results:
        print(doc["content"])

    print("\nHR ACCESS:")
    hr_results = filter_chunks_by_role(documents, "hr")

    for doc in hr_results:
        print(doc["content"])