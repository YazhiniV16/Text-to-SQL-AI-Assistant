import re


def validate_sql(query):

    # Remove extra spaces
    query = query.strip()

    # Allow only SELECT or WITH queries
    if not re.match(r"^(SELECT|WITH)\b", query, re.IGNORECASE):
        return False

    # Reject multiple SQL statements
    if ";" in query.rstrip(";"):
        return False

    # Reject modification commands
    forbidden_keywords = [
        "INSERT",
        "UPDATE",
        "DELETE",
        "DROP",
        "ALTER",
        "CREATE",
        "REPLACE",
        "ATTACH",
        "DETACH"
    ]

    for keyword in forbidden_keywords:
        pattern = r"\b" + keyword + r"\b"

        if re.search(pattern, query, re.IGNORECASE):
            return False

    return True