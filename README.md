
# Support Triage Agent – Bounded Tools

**Organization:** SWYNEX Technologies  
**Internship:** Agentic AI Development Internship  
**Task:** Task 1 – Define Bounded Tools

## 1. Project Overview

The Support Triage Agent is a Python-based simulation that evaluates support requests using predefined policy rules and bounded tools.

It demonstrates how an AI support agent can distinguish between permitted read-only requests, actions requiring human approval, and prohibited requests.

The application processes 24 synthetic support cases and generates decision results and validation evidence.

## 2. Project Objectives

- Define clear tool contracts and responsibilities.
- Apply input validation before processing requests.
- Implement read-only policy evaluation.
- Establish human approval boundaries for sensitive operations.
- Deny unsupported actions by default.
- Validate the system using normal, missing-input, and constraint-violation cases.

## 3. Technology Used

- Python 3
- CSV for practice input and result files
- JSON for summary output
- Python standard library
- Visual Studio Code

No third-party Python packages are required.

## 4. Project Structure

```text
support-triage-agent/
│
├── data/
│   └── practice-data.csv
│
├── src/
│   ├── bounded_tools.py
│   └── main.py
│
├── output/
│   ├── triage-results.csv
│   ├── validation-results.csv
│   └── summary.json
│
├── docs/
│   └── tool-contract.md
│
├── screenshots/
│
└── README.md
```

## 5. Input Dataset

The application uses `data/practice-data.csv`.

The dataset contains 24 synthetic records with five fields:

| Field | Description |
|---|---|
| case_id | Synthetic case identifier |
| intent | Support request category |
| requested_action | Requested operation |
| role | User role |
| expected_decision | Expected policy decision |

The original field names and case identifiers are preserved.

## 6. Policy Rules

| Intent | Requested Action | Expected Decision |
|---|---|---|
| password reset | read ticket | allow read |
| billing question | change plan | require approval |
| unknown request | delete account | deny |

Unsupported combinations are denied by default.

A request requiring approval is not executed automatically. It is only identified for human review.


## 7. Bounded Tools

The application defines and integrates five bounded tools into its case-processing workflow:

1. `validate_input` – Checks required fields and supported roles before processing.
2. `classify_request` – Identifies and normalizes the support request intent.
3. `evaluate_action` – Evaluates the requested action against predefined policy rules.
4. `read_ticket` – Simulates permitted read-only ticket access and blocks other requests.
5. `validate_decision` – Compares expected and observed policy decisions.

All five tools are invoked by the main processing workflow for valid input cases.

Invalid inputs are rejected before further processing.

The tools operate locally on synthetic practice data. No real customer information or external systems are accessed.

### Tool Execution Workflow

```text
Input Case
    |
    v
Input Validation
    |
    v
Request Classification
    |
    v
Policy Evaluation
    |
    v
Read-only Ticket Tool
    |
    v
Decision Validation
    |
    v
Generated Results
```

Approval-required and denied requests are blocked from ticket access. No account, billing, or plan modification is executed.

## 8. Setup and Execution

### Prerequisites

- Python 3 installed.
- Visual Studio Code or another code editor.

### Run the application

Open PowerShell in the project root directory.

Activate the virtual environment if it has not already been activated:

```powershell
.\.venv\Scripts\Activate.ps1
```

Run:

```powershell
python src\main.py
```

The program reads the CSV input, evaluates all cases, runs validation tests, and generates the output files.

No external packages need to be installed.

## 9. Execution Results

The application successfully processed all 24 practice cases.

| Decision | Observed Cases |
|---|---:|
| Allow read | 8 |
| Require approval | 8 |
| Deny | 8 |
| Total | 24 |

### Generated Files

- `triage-results.csv` – Case-by-case policy decisions.
- `validation-results.csv` – Validation test evidence.
- `summary.json` – Execution summary and decision counts.

## 10. Validation Evidence

Three validation scenarios were executed.

| Test ID | Test Case | Expected Result | Observed Result |
|---|---|---|---|
| T01 | Normal supported request | allow read | PASS |
| T02 | Missing required role field | invalid input | PASS |
| T03 | Unsupported action constraint | deny | PASS |

**Validation outcome:** 3 out of 3 tests passed.

The observed results are recorded in `output/validation-results.csv`.

## 11. Assumptions

- The practice records are synthetic.
- The supplied expected decisions are treated as the reference policy outcomes.
- The supported roles are agent, owner, and requester.
- The supplied policy decisions do not vary by role.
- A human must explicitly approve sensitive actions outside this simulation.
- Unsupported intent and action combinations are denied.

## 12. Limitations

- The application is a local simulation.
- It does not connect to a real ticketing platform.
- It does not authenticate users or verify real-world identities.
- It does not execute account, billing, or plan modifications.
- Human approval is represented as a policy decision, not an implemented approval workflow.
- The fixed policy rules are intended for demonstration and require further review before any real deployment.

## 13. Safety and Security

- No real customer information is used.
- No credentials or API keys are stored.
- No production systems are accessed.
- The application does not expose write or delete tools.
- Approval-required and denied actions are not executed.

## 14. Original-to-Output Workflow

```text
Original Practice Dataset
          |
          v
Input Validation
          |
          v
Request Classification
          |
          v
Policy Evaluation
          |
          v
Decision:
  |         |          |
  v         v          v
Allow     Require     Deny
Read     Approval
  |         |          |
  v         v          v
Read-only  Human     Blocked
Simulation Review    Request
          |
          v
Decision Validation
          |
          v
CSV and JSON Outputs
```

## 15. Conclusion

The Support Triage Agent demonstrates bounded tool design, read-only operations, input validation, default-deny policy enforcement, and human approval boundaries.

All 24 synthetic practice cases were processed successfully, and all three validation scenarios passed.

The project provides a reproducible foundation for understanding safe tool design in agentic AI systems.


## 16. Project Screenshots

### 1. Project Structure

This screenshot shows the complete project folder structure and its main files.

![Project Structure](screenshots/project-structure.png)

### 2. Successful Execution

This screenshot demonstrates successful processing of all 24 practice cases, including the decision counts and validation results.

![Successful Execution](screenshots/successful-execution.png)

### 3. Validation Results

This screenshot displays the three validation test cases and their results.

![Validation Results](screenshots/output/validation-results.png)
