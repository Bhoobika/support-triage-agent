
"""
SWYNEX Technologies
Agentic AI Development Internship - Task 1

Project: Support Triage Agent (Simulated)

Purpose:
Define bounded, read-only tools and approval boundaries.

All inputs are synthetic practice data.
No real customer accounts or production systems are accessed.
"""

from typing import Any


# --------------------------------------------------
# 1. POLICY DECISIONS
# --------------------------------------------------

ALLOW_READ = "allow read"
REQUIRE_APPROVAL = "require approval"
DENY = "deny"


# --------------------------------------------------
# 2. SUPPORTED ROLES
# --------------------------------------------------

SUPPORTED_ROLES = {"agent", "owner", "requester"}


# --------------------------------------------------
# 3. BOUNDED TOOL CONTRACT
# --------------------------------------------------

POLICY_RULES = {
    ("password reset", "read ticket"): ALLOW_READ,
    ("billing question", "change plan"): REQUIRE_APPROVAL,
    ("unknown request", "delete account"): DENY,
}


# --------------------------------------------------
# 4. INPUT VALIDATION TOOL
# --------------------------------------------------

def validate_input(case: dict) -> tuple[bool, str]:
    """
    Check whether the input contains all required fields.

    Permission: Read-only
    """

    if not isinstance(case, dict):
        return False, "Input must be a dictionary."

    required_fields = {
        "case_id",
        "intent",
        "requested_action",
        "role"
    }

    missing_fields = required_fields - case.keys()

    if missing_fields:
        return False, (
            "Missing required fields: "
            + ", ".join(sorted(missing_fields))
        )

    for field in required_fields:
        value = case[field]

        if not isinstance(value, str) or not value.strip():
            return False, f"Invalid or empty field: {field}"

    if case["role"].strip().lower() not in SUPPORTED_ROLES:
        return False, "Unsupported role."

    return True, "Input validation successful."


# --------------------------------------------------
# 5. REQUEST CLASSIFICATION TOOL
# --------------------------------------------------

def classify_request(case: dict) -> dict:
    """
    Identify the support request intent.

    Permission: Read-only
    """

    valid, message = validate_input(case)

    if not valid:
        return {
            "status": "invalid",
            "message": message
        }

    return {
        "status": "success",
        "intent": case["intent"].strip().lower()
    }


# --------------------------------------------------
# 6. ACTION EVALUATION TOOL
# --------------------------------------------------

def evaluate_action(case: dict) -> dict:
    """
    Evaluate the requested action against fixed policies.

    Possible decisions:
    - allow read
    - require approval
    - deny

    This function never executes the requested action.
    """

    valid, message = validate_input(case)

    if not valid:
        return {
            "decision": DENY,
            "status": "invalid",
            "reason": message
        }

    intent = case["intent"].strip().lower()
    action = case["requested_action"].strip().lower()

    decision = POLICY_RULES.get(
        (intent, action),
        DENY
    )

    explanations = {
        ALLOW_READ: (
            "Ticket reading is permitted for this "
            "supported request."
        ),

        REQUIRE_APPROVAL: (
            "Plan changes require explicit human approval. "
            "No change has been performed."
        ),

        DENY: (
            "The requested operation is not permitted "
            "by the defined policy."
        )
    }

    return {
        "case_id": case["case_id"],
        "role": case["role"].strip().lower(),
        "intent": intent,
        "requested_action": action,
        "decision": decision,
        "reason": explanations[decision],
        "action_executed": False
    }


# --------------------------------------------------
# 7. READ-ONLY TICKET TOOL
# --------------------------------------------------

def read_ticket(case: dict) -> dict:
    """
    Simulate read-only ticket access.

    No external system is accessed.
    No ticket information is modified.
    """

    result = evaluate_action(case)

    if result.get("decision") != ALLOW_READ:
        return {
            "status": "blocked",
            "decision": result.get("decision"),
            "message": "Ticket data cannot be returned."
        }

    return {
        "status": "success",
        "case_id": case["case_id"],
        "intent": result["intent"],
        "access": "read-only"
    }


# --------------------------------------------------
# 8. DECISION VALIDATION TOOL
# --------------------------------------------------

def validate_decision(case: dict) -> dict:
    """
    Compare the observed decision with the expected decision.
    """

    result = evaluate_action(case)

    if result.get("status") == "invalid":
        return {
            "status": "invalid",
            "message": result["reason"]
        }

    expected = case.get("expected_decision")

    if not isinstance(expected, str) or not expected.strip():
        return {
            "status": "incomplete",
            "observed": result["decision"],
            "message": "Expected decision is missing."
        }

    passed = (
        result["decision"] == expected.strip().lower()
    )

    return {
        "status": "passed" if passed else "failed",
        "expected": expected.strip().lower(),
        "observed": result["decision"]
    }
