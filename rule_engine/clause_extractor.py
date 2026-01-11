# import re

# def extract_clauses(text: str) -> dict:
#     """
#     Extracts important loan clauses using regex.
#     Returns structured clause data.
#     """

#     clauses = {}

#     # Interest Rate
#     interest_match = re.search(r"interest rate\s*[:\-]?\s*(\d+(\.\d+)?)\s*%", text, re.IGNORECASE)
#     if interest_match:
#         clauses["interest_rate"] = {
#             "raw": interest_match.group(0),
#             "value": float(interest_match.group(1))
#         }

#     # Default Period (days)
#     default_match = re.search(r"default.*?(\d+)\s*days", text, re.IGNORECASE)
#     if default_match:
#         clauses["default_period"] = {
#             "raw": default_match.group(0),
#             "value": int(default_match.group(1))
#         }

#     # Penalty Clause (textual)
#     penalty_match = re.search(r"penalty clause\s*[:\-]?\s*(.*)", text, re.IGNORECASE)
#     if penalty_match:
#         clauses["penalty"] = {
#             "raw": penalty_match.group(1).strip(),
#             "value": None
#         }

#     return clauses


# import re


# def extract_clauses(text: str) -> dict:
#     """
#     Extracts important loan clauses from plain text.

#     Args:
#         text (str): Plain text extracted from PDF or TXT

#     Returns:
#         dict: Structured clauses with raw text and numeric values
#     """

#     clauses = {}

#     if not text or not text.strip():
#         return clauses

#     # 🔹 Interest Rate
#     interest_match = re.search(
#         r"(interest rate|rate of interest).*?(\d+(\.\d+)?)\s*%",
#         text,
#         re.IGNORECASE
#     )
#     if interest_match:
#         clauses["interest_rate"] = {
#             "raw": interest_match.group(0).strip(),
#             "value": float(interest_match.group(2))
#         }

#     # 🔹 Default Period (days)
#     default_match = re.search(
#         r"(default|overdue).*?(\d+)\s*days",
#         text,
#         re.IGNORECASE
#     )
#     if default_match:
#         clauses["default_period"] = {
#             "raw": default_match.group(0).strip(),
#             "value": int(default_match.group(2))
#         }

#     # 🔹 Penalty / Late Fee Clause (textual)
#     penalty_match = re.search(
#         r"(penalty clause|penalty|late fee|late payment).*",
#         text,
#         re.IGNORECASE
#     )
#     if penalty_match:
#         clauses["penalty"] = {
#             "raw": penalty_match.group(0).strip(),
#             "value": None
#         }

#     return clauses

import re


def extract_clauses(text: str) -> dict:
    """
    Extract important loan clauses from plain text.
    Supports multi-line legal clauses (Penalty etc.).
    """

    clauses = {}

    if not text or not text.strip():
        return clauses

    # Normalize text
    clean_text = re.sub(r"\n+", "\n", text).strip()

    # -------------------------------
    # 🔹 Interest Rate (single-line)
    # -------------------------------
    interest_match = re.search(
        r"(interest rate|rate of interest)[^\n]*?(\d+(\.\d+)?)\s*%",
        clean_text,
        re.IGNORECASE
    )
    if interest_match:
        clauses["interest_rate"] = {
            "raw": interest_match.group(0).strip(),
            "value": float(interest_match.group(2))
        }

    # -------------------------------
    # 🔹 Default Period (single-line or wrapped)
    # -------------------------------
    default_match = re.search(
        r"(default|overdue)[^\n]*?(\d+)\s*days",
        clean_text,
        re.IGNORECASE
    )
    if default_match:
        clauses["default_period"] = {
            "raw": default_match.group(0).strip(),
            "value": int(default_match.group(2))
        }

    # -------------------------------
    # 🔹 Penalty Clause (MULTI-LINE FIX)
    # -------------------------------
    penalty_match = re.search(
        r"(penalty clause\s*:?\s*[\s\S]{0,300})",
        clean_text,
        re.IGNORECASE
    )

    if penalty_match:
        penalty_text = penalty_match.group(1)

        # Stop at next section heading if present
        penalty_text = re.split(
            r"\n\s*(other terms|reporting|termination|governing law)\b",
            penalty_text,
            flags=re.IGNORECASE
        )[0]

        clauses["penalty"] = {
            "raw": penalty_text.strip(),
            "value": None
        }

    return clauses
