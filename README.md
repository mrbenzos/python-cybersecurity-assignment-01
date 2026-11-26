# CyberGuard - Personal Account Security Monitoring System

CyberGuard is a beginner-friendly Python console application developed as part of **Python & Cybersecurity Assignment 01**. It simulates an introductory security monitoring tool designed to inspect user account profiles, analyze authentication anomalies (such as failed logins), evaluate password strength, and generate an actionable Security Analyst Report.

---

## Features

- **Welcome Terminal Screen:** Displays a clean SOC analyst introductory banner.
- **User Information Collection:** Collects username, email, password, age, IP address, failed login count, and active status.
- **Account Status Conversion:** Uses basic conditional logic to map user input into Boolean (`True` / `False`) status flags.
- **Password Strength Assessment:** Evaluates password resilience based on character count without exposing plain text in the final report.
- **Threat Detection Engine:**
  - Detects normal baseline activity (0 failed attempts).
  - Flags low security warnings for intermittent failed logins (1 to 4 attempts).
  - Triggers critical brute-force alerts if failed attempts reach 5 or more.
  - Recognizes inactive account restrictions.
- **Dynamic Security Report:** Prints formatted output with risk evaluation, threat status (`LOW`, `MEDIUM`, or `HIGH`), and mitigation advice.

---

## Technical Constraints & Concepts Applied

This project strictly adheres to fundamental procedural Python concepts:
- Variables & clean naming conventions.
- Standard data types: `str`, `int`, `float`, and `bool`.
- Type conversion via `int()`, `float()`, and `str()`.
- Conditional branching using `if`, `elif`, and `else`.
- String formatting, string concatenation, and comparison operators (`==`, `<`, `>=`, `and`, `or`).
- **No advanced constructs:** Loops, functions, collections (lists/dicts), and classes were intentionally omitted to practice core logic flow.

---

## How to Run the Program

1. Ensure you have Python 3 installed on your system.
2. Clone or download this repository.
3. Open a terminal or command prompt in the project directory.
4. Run:
   ```bash
   python cyberguard.py
   ```
   *(or `python user_security_system.py`)*
5. Follow the interactive prompts in the console.

---

## Test Scenarios Verified

| Scenario | Input Profile | Expected Outcome |
| :--- | :--- | :--- |
| **Test 1: Normal Account** | Attempts: `0`, Status: `Active`, Password: `SecurePass123` | Threat Level: **LOW** / No failed logins detected |
| **Test 2: Suspicious Account** | Attempts: `7`, Status: `Active`, Password: `mypassword123` | Threat Level: **HIGH** / Possible brute-force attack |
| **Test 3: Disabled Account** | Attempts: `2`, Status: `Inactive`, Password: `hello123` | Notice: Account access disabled / Moderate password |

---

## Security Best Practice Note
In compliance with cybersecurity confidentiality rules, plain-text passwords collected during the session are never printed to the screen or output report.
