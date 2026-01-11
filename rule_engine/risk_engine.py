# from config.settings import RISK_THRESHOLDS

# def assess_risk(comparison: dict) -> dict:
#     """
#     Converts clause comparison into risk levels.
#     """

#     risk_report = {}

#     for clause, data in comparison.items():
#         status = data["status"]
#         risk = "LOW"
#         reason = "No significant deviation."

#         if clause == "interest_rate" and status == "increased":
#             diff = data["customer"]["value"] - data["standard"]["value"]
#             if diff > RISK_THRESHOLDS["interest_rate_increase"]:
#                 risk = "HIGH"
#                 reason = f"Interest rate increased by {diff}%."
#             else:
#                 risk = "MEDIUM"
#                 reason = f"Slight interest rate increase of {diff}%."

#         elif clause == "default_period" and status == "decreased":
#             diff = data["standard"]["value"] - data["customer"]["value"]
#             if diff > RISK_THRESHOLDS["default_days_decrease"]:
#                 risk = "HIGH"
#                 reason = f"Default period reduced by {diff} days."
#             else:
#                 risk = "MEDIUM"
#                 reason = f"Slight reduction in default period ({diff} days)."

#         elif clause == "penalty" and status in ["text_changed", "missing"]:
#             risk = "MEDIUM"
#             reason = "Penalty clause wording changed or unclear."

#         risk_report[clause] = {
#             "risk": risk,
#             "reason": reason,
#             "status": status
#         }

#     return risk_report


from config.settings import RISK_THRESHOLDS


def assess_risk(comparison_result: dict) -> dict:
    """
    Converts clause comparison results into rule-based risk assessment.

    Args:
        comparison_result (dict): Output of comparator.py

    Returns:
        dict: Clause-wise risk report with explanation
    """

    risk_report = {}

    for clause_name, data in comparison_result.items():
        status = data.get("status")

        # Default values
        risk = "LOW"
        reason = "No significant deviation detected."

        # 🔹 Interest Rate Rules
        if clause_name == "interest_rate":
            if status == "increased":
                std_val = data["standard"]["value"]
                cust_val = data["customer"]["value"]
                diff = cust_val - std_val

                if diff > RISK_THRESHOLDS["interest_rate_increase"]:
                    risk = "HIGH"
                    reason = f"Interest rate increased by {diff}% compared to standard."
                else:
                    risk = "MEDIUM"
                    reason = f"Slight interest rate increase of {diff}%."

        # 🔹 Default Period Rules
        elif clause_name == "default_period":
            if status == "decreased":
                std_val = data["standard"]["value"]
                cust_val = data["customer"]["value"]
                diff = std_val - cust_val

                if diff > RISK_THRESHOLDS["default_days_decrease"]:
                    risk = "HIGH"
                    reason = f"Default period reduced by {diff} days."
                else:
                    risk = "MEDIUM"
                    reason = f"Minor reduction in default period by {diff} days."

        # 🔹 Penalty / Legal Wording Rules
        elif clause_name == "penalty":
            if status in ["text_changed", "missing"]:
                risk = "MEDIUM"
                reason = "Penalty clause wording is unclear or modified."

        risk_report[clause_name] = {
            "risk": risk,
            "status": status,
            "reason": reason
        }

    return risk_report

