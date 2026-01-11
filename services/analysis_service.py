from rule_engine.pdf_reader import extract_text_from_pdf
from rule_engine.clause_extractor import extract_clauses
from rule_engine.comparator import compare_clauses
from rule_engine.risk_engine import assess_risk
from semantic_engine.risk_mapper import adjust_risk_with_semantics


def analyze_loan(standard_text_path: str, customer_file_path: str) -> dict:
    """
    Complete loan analysis pipeline:
    Standard text + Customer PDF/TXT → Risk report
    """

    # 1️⃣ Load standard loan agreement (baseline)
    with open(standard_text_path, "r", encoding="utf-8") as f:
        standard_text = f.read()

    # 2️⃣ Load customer document (PDF or TXT)
    if customer_file_path.lower().endswith(".pdf"):
        customer_text = extract_text_from_pdf(customer_file_path)
    else:
        with open(customer_file_path, "r", encoding="utf-8") as f:
            customer_text = f.read()

    # Safety fallback (never crash pipeline)
    if not customer_text:
        customer_text = ""

    # 3️⃣ Extract clauses from both documents
    standard_clauses = extract_clauses(standard_text)
    customer_clauses = extract_clauses(customer_text)

    # 4️⃣ Compare clauses (fact-level)
    comparison_result = compare_clauses(
        standard_clauses,
        customer_clauses
    )

    # 5️⃣ Rule-based risk assessment
    rule_based_risk = assess_risk(comparison_result)

    # 6️⃣ AI semantic adjustment (assist only)
    final_risk_report = adjust_risk_with_semantics(
        comparison_result,
        rule_based_risk
    )

    # 7️⃣ Final structured output for UI
    return {
        "risk_report": final_risk_report
    }
