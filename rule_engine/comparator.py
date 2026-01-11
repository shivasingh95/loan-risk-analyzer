# def compare_clauses(standard: dict, customer: dict) -> dict:
#     """
#     Compares standard clauses with customer clauses.
#     """

#     comparison = {}

#     for clause, std_data in standard.items():
#         cust_data = customer.get(clause)

#         if not cust_data:
#             comparison[clause] = {
#                 "standard": std_data,
#                 "customer": None,
#                 "status": "missing"
#             }
#             continue

#         if std_data["value"] is not None and cust_data["value"] is not None:
#             if cust_data["value"] > std_data["value"]:
#                 status = "increased"
#             elif cust_data["value"] < std_data["value"]:
#                 status = "decreased"
#             else:
#                 status = "same"
#         else:
#             status = "text_changed"

#         comparison[clause] = {
#             "standard": std_data,
#             "customer": cust_data,
#             "status": status
#         }

#     return comparison

def compare_clauses(standard_clauses: dict, customer_clauses: dict) -> dict:
    """
    Compares standard loan clauses with customer loan clauses.

    Args:
        standard_clauses (dict): Clauses extracted from standard loan
        customer_clauses (dict): Clauses extracted from customer loan

    Returns:
        dict: Clause-wise comparison result
    """

    comparison_result = {}

    for clause_name, std_data in standard_clauses.items():
        cust_data = customer_clauses.get(clause_name)

        # 🔹 Case 1: Clause missing in customer document
        if cust_data is None:
            comparison_result[clause_name] = {
                "standard": std_data,
                "customer": None,
                "status": "missing"
            }
            continue

        std_value = std_data.get("value")
        cust_value = cust_data.get("value")

        # 🔹 Case 2: Numeric comparison possible
        if std_value is not None and cust_value is not None:
            if cust_value > std_value:
                status = "increased"
            elif cust_value < std_value:
                status = "decreased"
            else:
                status = "same"

        # 🔹 Case 3: Text-only comparison (penalty, wording)
        else:
            if std_data.get("raw") != cust_data.get("raw"):
                status = "text_changed"
            else:
                status = "same"

        comparison_result[clause_name] = {
            "standard": std_data,
            "customer": cust_data,
            "status": status
        }

    return comparison_result
