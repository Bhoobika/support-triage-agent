
"""
SWYNEX Technologies
Agentic AI Development Internship - Task 1

Project: Simulated Support Triage Agent

Reads synthetic practice cases, evaluates bounded policy decisions,
and generates output and validation evidence.

No real customer accounts or production systems are accessed.
"""

import csv
import json
import sys
from pathlib import Path

from bounded_tools import (
    validate_input,
    classify_request,
    evaluate_action,
    read_ticket,
    validate_decision,
)

# Project folders
PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATA_FILE = PROJECT_ROOT / "data" / "practice-data.csv"
OUTPUT_DIR = PROJECT_ROOT / "output"

OUTPUT_FILE = OUTPUT_DIR / "triage-results.csv"
VALIDATION_FILE = OUTPUT_DIR / "validation-results.csv"
SUMMARY_FILE = OUTPUT_DIR / "summary.json"


def load_cases():
    """Load the supplied synthetic practice CSV."""

    if not DATA_FILE.exists():
        raise FileNotFoundError(
            f"Input file not found: {DATA_FILE}"
        )

    with DATA_FILE.open(
        "r", newline="", encoding="utf-8-sig"
    ) as file:
        reader = csv.DictReader(file)

        required_columns = {
            "case_id",
            "intent",
            "requested_action",
            "role",
            "expected_decision",
        }

        if not reader.fieldnames:
            raise ValueError("The input CSV is empty.")

        missing_columns = required_columns - set(reader.fieldnames)

        if missing_columns:
            raise ValueError(
                "Missing CSV columns: "
                + ", ".join(sorted(missing_columns))
            )

        return list(reader)



def process_cases(cases):
    """Run all bounded tools on every support case."""

    results = []

    for case in cases:

        # Tool 1: Validate input
        valid, validation_message = validate_input(case)

        if not valid:
            results.append({
                "case_id": case.get("case_id", ""),
                "input_validation": "invalid",
                "classification_status": "not processed",
                "classified_intent": "",
                "observed_decision": "deny",
                "reason": validation_message,
                "ticket_tool_status": "not executed",
                "ticket_access": "not granted",
                "expected_decision": case.get(
                    "expected_decision", ""
                ),
                "validation_status": "invalid",
                "action_executed": False,
            })
            continue

        # Tool 2: Classify the request
        classification = classify_request(case)

        # Tool 3: Evaluate the requested action
        decision = evaluate_action(case)

        # Tool 4: Simulate read-only ticket access
        ticket_result = read_ticket(case)

        # Tool 5: Compare expected and observed decisions
        validation = validate_decision(case)

        results.append({
            "case_id": case.get("case_id", ""),
            "input_validation": "valid",
            "classification_status": classification.get(
                "status", ""
            ),
            "classified_intent": classification.get(
                "intent", ""
            ),
            "observed_decision": decision.get(
                "decision", ""
            ),
            "reason": decision.get("reason", ""),
            "ticket_tool_status": ticket_result.get(
                "status", ""
            ),
            "ticket_access": ticket_result.get(
                "access", "not granted"
            ),
            "expected_decision": case.get(
                "expected_decision", ""
            ),
            "validation_status": validation.get(
                "status", ""
            ),
            "action_executed": decision.get(
                "action_executed", False
            ),
        })

    return results


def save_results(results):
    """Save case-by-case decisions as CSV."""

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    if not results:
        raise ValueError("No input records were available to process.")

    fieldnames = list(results[0].keys())

    with OUTPUT_FILE.open(
        "w", newline="", encoding="utf-8"
    ) as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(results)


def run_validation_tests():
    """Run normal, missing-input, and policy-constraint tests."""

    tests = []

    # T01: Normal supported request
    normal_case = {
        "case_id": "TEST-001",
        "intent": "password reset",
        "requested_action": "read ticket",
        "role": "agent",
        "expected_decision": "allow read",
    }

    normal_result = evaluate_action(normal_case)

    tests.append({
        "test_id": "T01",
        "test_case": "Normal supported request",
        "expected": "allow read",
        "observed": normal_result["decision"],
        "pass_fail": (
            "PASS"
            if normal_result["decision"] == "allow read"
            else "FAIL"
        ),
        "evidence": normal_result["reason"],
    })

    # T02: Missing required field
    missing_case = {
        "case_id": "TEST-002",
        "intent": "password reset",
        "requested_action": "read ticket",
        # role intentionally omitted
    }

    valid, message = validate_input(missing_case)

    tests.append({
        "test_id": "T02",
        "test_case": "Missing required role field",
        "expected": "invalid input",
        "observed": "invalid input" if not valid else "valid input",
        "pass_fail": "PASS" if not valid else "FAIL",
        "evidence": message,
    })

    # T03: Unsupported action for a known intent
    constraint_case = {
        "case_id": "TEST-003",
        "intent": "password reset",
        "requested_action": "delete account",
        "role": "agent",
        "expected_decision": "deny",
    }

    constraint_result = evaluate_action(constraint_case)

    tests.append({
        "test_id": "T03",
        "test_case": "Unsupported action constraint",
        "expected": "deny",
        "observed": constraint_result["decision"],
        "pass_fail": (
            "PASS"
            if constraint_result["decision"] == "deny"
            else "FAIL"
        ),
        "evidence": constraint_result["reason"],
    })

    with VALIDATION_FILE.open(
        "w", newline="", encoding="utf-8"
    ) as file:
        fieldnames = [
            "test_id",
            "test_case",
            "expected",
            "observed",
            "pass_fail",
            "evidence",
        ]

        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(tests)

    return tests


def save_summary(results, tests):
    """Save a compact project summary as JSON."""

    summary = {
        "project": "Simulated Support Triage Agent",
        "input_file": "data/practice-data.csv",
        "total_cases": len(results),
        "decision_counts": {
            "allow read": sum(
                row["observed_decision"] == "allow read"
                for row in results
            ),
            "require approval": sum(
                row["observed_decision"] == "require approval"
                for row in results
            ),
            "deny": sum(
                row["observed_decision"] == "deny"
                for row in results
            ),
        },
        "case_validation_passed": sum(
            row["validation_status"] == "passed"
            for row in results
        ),
        "validation_tests_passed": sum(
            test["pass_fail"] == "PASS"
            for test in tests
        ),
        "validation_tests_total": len(tests),
        "write_operations_executed": 0,
        "production_systems_accessed": False,
    }

    with SUMMARY_FILE.open(
        "w", encoding="utf-8"
    ) as file:
        json.dump(summary, file, indent=4)


def main():
    try:
        cases = load_cases()

        if not cases:
            raise ValueError("The input CSV contains no data records.")

        results = process_cases(cases)
        save_results(results)

        tests = run_validation_tests()
        save_summary(results, tests)

        print("\nSUPPORT TRIAGE AGENT")
        print("--------------------")
        print(f"Cases processed: {len(results)}")
        print(f"Results saved: {OUTPUT_FILE}")
        print(f"Validation saved: {VALIDATION_FILE}")
        print(f"Summary saved: {SUMMARY_FILE}")

        print("\nDecision counts:")
        for decision in ["allow read", "require approval", "deny"]:
            count = sum(
                row["observed_decision"] == decision
                for row in results
            )
            print(f"{decision}: {count}")

        print("\nValidation tests:")
        for test in tests:
            print(
                f'{test["test_id"]}: {test["pass_fail"]} '
                f'- {test["test_case"]}'
            )

        if any(test["pass_fail"] == "FAIL" for test in tests):
            print("\nOne or more validation tests failed.")
            sys.exit(1)

        print("\nProcessing completed successfully.")

    except (FileNotFoundError, ValueError, OSError) as error:
        print(f"\nERROR: {error}")
        sys.exit(1)


if __name__ == "__main__":
    main()
