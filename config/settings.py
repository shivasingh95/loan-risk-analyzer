# config/settings.py

RISK_THRESHOLDS = {
    "interest_rate_increase": 1.0,   # percent
    "default_days_decrease": 15      # days
}

CLAUSE_WEIGHTS = {
    "interest_rate": 3,
    "default_period": 3,
    "penalty": 2
}

RISK_LEVELS = {
    "LOW": {"color": "green"},
    "MEDIUM": {"color": "orange"},
    "HIGH": {"color": "red"}
}
