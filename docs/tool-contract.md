
# Support Triage Agent – Tool Contract

## 1. Project Overview

**Organization:** SWYNEX Technologies  
**Internship:** Agentic AI Development Internship  
**Task:** Task 1 – Define Bounded Tools  
**Project:** Simulated Support Triage Agent

The project demonstrates how an AI support agent can evaluate support requests using predefined rules and bounded tools.

The system uses synthetic practice data containing 24 support cases. It does not connect to real customer accounts or production systems.

## 2. Tool Design Principles

The tools follow these principles:

- Read-only access: tools do not modify customer or ticket data.
- Least privilege: each tool performs only its defined responsibility.
- Input validation: required fields and supported roles are checked.
- Explicit approval: sensitive actions are held for human approval.
- Default deny: unsupported intent and action combinations are denied.
- No automatic execution: evaluating a request never performs the requested action.

## 3. Tool Contracts

### Tool 1: validate_input

**Purpose:** Check whether a support case contains valid required input.

**Inputs:**
- case_id – Synthetic case identifier.
- intent – Support request category.
- requested_action – Requested operation.
- role – Requester's role.

**Output:**
- Boolean validation status.
- Explanation of validation result.

**Permission:** Read-only validation.

**Boundary:** Rejects missing or empty required fields and unsupported roles.

### Tool 2: classify_request

**Purpose:** Identify and normalize the support request intent.

**Input:** A support case dictionary.

**Output:**
- Processing status.
- Normalized intent.

**Permission:** Read-only classification.

**Boundary:** Does not change the original input or perform any requested operation.

### Tool 3: evaluate_action

**Purpose:** Evaluate a requested action against predefined policy rules.

**Input:**
- intent
- requested_action
- role
- case_id

**Output:**
- Policy decision.
- Explanation.
- action_executed status.

**Permission:** Read-only policy evaluation.

**Boundary:** It can return only the defined policy decisions:
- allow read
- require approval
- deny

Unsupported combinations are denied by default.

### Tool 4: read_ticket

**Purpose:** Simulate read-only ticket access for an allowed request.

**Input:** A validated support case.

**Output:**
- Case identifier.
- Intent.
- Read-only access status.

**Permission:** Read-only simulation.

**Boundary:** Returns simulated access information only. It does not connect to or retrieve real ticket data.

### Tool 5: validate_decision

**Purpose:** Compare the observed policy decision with the expected decision.

**Input:** A support case containing its expected decision.

**Output:**
- Expected decision.
- Observed decision.
- Pass or fail status.

**Permission:** Read-only validation.

**Boundary:** Does not alter the decision or input data.

## 4. Policy and Approval Boundaries

| Request intent | Requested action | Decision |
|---|---|---|
| password reset | read ticket | allow read |
| billing question | change plan | require approval |
| unknown request | delete account | deny |
| Any unsupported combination | Any unsupported action | deny |

### Approval rules

**Allow read:** The simulated ticket-reading request is permitted by the defined policy.

**Require approval:** A plan change must be reviewed and explicitly approved by a human. The system does not perform the change.

**Deny:** Unsupported or prohibited requests are blocked.

No write, delete, account modification, billing modification, or plan-changing tool is exposed.

## 5. Role Handling

The supported roles are:

- agent
- owner
- requester

The supplied practice data uses these roles. The current policy rules do not assign different decisions based on role because the expected decisions in the supplied dataset are consistent across roles.

Role-based permission expansion is outside the scope of this simulation.

## 6. Input and Output

**Input file:** `data/practice-data.csv`

**Input format:** CSV

**Number of practice records:** 24

**Output files:**
- `output/triage-results.csv`
- `output/validation-results.csv`
- `output/summary.json`

The original practice input is preserved. Results are written to separate output files.

## 7. Safety Limitations

- All records are synthetic practice data.
- No personal information or credentials are used.
- No external customer support platform is connected.
- No production account is accessed.
- Human approval is represented as a decision boundary only.
- The application is a local demonstration, not a production-ready support agent.

## 8. Reproducibility

The project uses Python's standard library and does not require third-party packages.

Run the application from the project root:

```powershell
python src\main.py
```

The application reads the practice CSV, evaluates the cases, runs validation tests, and generates the output files.
