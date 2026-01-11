# from semantic_engine.embedder import embed_text
# from semantic_engine.similarity_checker import compute_similarity

# SEMANTIC_WEAK_THRESHOLD = 0.65

# def adjust_risk_with_semantics(comparison: dict, risk_report: dict) -> dict:
#     """
#     Adjusts rule-based risk using semantic similarity.
#     """

#     for clause, comp_data in comparison.items():
#         std = comp_data.get("standard")
#         cust = comp_data.get("customer")

#         if not std or not cust:
#             continue

#         std_text = std.get("raw", "")
#         cust_text = cust.get("raw", "")

#         std_vec = embed_text(std_text)
#         cust_vec = embed_text(cust_text)

#         similarity = compute_similarity(std_vec, cust_vec)

#         # Semantic weakening detected
#         if similarity < SEMANTIC_WEAK_THRESHOLD:
#             current_risk = risk_report[clause]["risk"]

#             if current_risk == "LOW":
#                 risk_report[clause]["risk"] = "MEDIUM"
#             elif current_risk == "MEDIUM":
#                 risk_report[clause]["risk"] = "HIGH"

#             risk_report[clause]["reason"] += (
#                 f" Semantic analysis shows weakened wording (similarity={similarity:.2f})."
#             )

#             risk_report[clause]["semantic_similarity"] = similarity
#         else:
#             risk_report[clause]["semantic_similarity"] = similarity

#     return risk_report


from semantic_engine.embedder import embed_text
from semantic_engine.similarity_checker import compute_similarity

# Semantic similarity threshold
SEMANTIC_WEAK_THRESHOLD = 0.65


def adjust_risk_with_semantics(comparison_result: dict, risk_report: dict) -> dict:
    """
    Adjusts rule-based risk using semantic similarity between
    standard clause wording and customer clause wording.

    Args:
        comparison_result (dict): Output from comparator.py
        risk_report (dict): Output from risk_engine.py

    Returns:
        dict: Final risk report after semantic adjustment
    """

    for clause_name, comp_data in comparison_result.items():

        # Clause must exist in risk report
        if clause_name not in risk_report:
            continue

        std_clause = comp_data.get("standard")
        cust_clause = comp_data.get("customer")

        # If either side missing, skip semantic check
        if not std_clause or not cust_clause:
            continue

        std_text = std_clause.get("raw", "")
        cust_text = cust_clause.get("raw", "")

        # Generate embeddings
        std_vector = embed_text(std_text)
        cust_vector = embed_text(cust_text)

        # Compute semantic similarity
        similarity_score = compute_similarity(std_vector, cust_vector)

        # Store similarity for UI / audit
        risk_report[clause_name]["semantic_similarity"] = round(similarity_score, 2)

        # If wording is semantically weakened
        if similarity_score < SEMANTIC_WEAK_THRESHOLD:

            current_risk = risk_report[clause_name]["risk"]

            # Escalate risk (never downgrade)
            if current_risk == "LOW":
                risk_report[clause_name]["risk"] = "MEDIUM"
            elif current_risk == "MEDIUM":
                risk_report[clause_name]["risk"] = "HIGH"

            # Append explanation
            risk_report[clause_name]["reason"] += (
                " Semantic analysis indicates weakened contractual wording."
            )

    return risk_report
