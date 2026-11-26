# ========================================
# CYBERGUARD v1.0
# Personal Account Security Monitoring System
# Assignment 01 - Practical Programming
# ========================================

# Feature 1: Welcome Screen
print("========================================")
print("           CYBERGUARD v1.0")
print("     PERSONAL SECURITY MONITORING SYSTEM")
print("========================================")
print("")
print("Welcome, Security Analyst!")
print("")
print("Your mission is to monitor account")
print("information and identify potential threats.")
print("")
print("Starting security assessment...")
print("")

# Feature 2: User Information Collection
print("--- [ ACCOUNT REGISTRATION & INPUT ] ---")
username = input("Enter Username: ")
email = input("Enter Email Address: ")
password = input("Enter Password: ")

age_input = input("Enter Age: ")
age = int(age_input)

ip_address = input("Enter IP Address: ")

failed_attempts_input = input("Enter Failed Login Attempts: ")
failed_attempts = int(failed_attempts_input)

status_input = input("Is the account Active or Inactive? (Active/Inactive): ")

# Convert status input to Boolean using if/else
if status_input == "Active" or status_input == "active":
    is_active = True
    account_status_text = "ACTIVE"
else:
    is_active = False
    account_status_text = "INACTIVE"

# Demonstration of float conversion and type check
risk_multiplier = float(1.5)
calculated_risk_score = float(failed_attempts) * risk_multiplier

# Feature 4: Password Strength Checker
password_length = len(password)

if password_length < 8:
    password_strength = "WEAK"
elif password_length >= 8 and password_length <= 11:
    password_strength = "MODERATE"
else:
    password_strength = "STRONG"

# Feature 3: Security Threat Detection & Threat Level Calculation
# Threat detection messages and final status
threat_message_1 = ""
threat_message_2 = ""
threat_level = "LOW"
recommendation = ""

# Check failed login attempts
if failed_attempts == 0:
    threat_message_1 = "[INFO] No failed login attempts detected."
elif failed_attempts >= 1 and failed_attempts <= 4:
    threat_message_1 = "[ALERT] Low security alert: Few failed login attempts recorded."
    threat_level = "MEDIUM"
else:
    threat_message_1 = "[CRITICAL] Multiple failed login attempts!"
    threat_message_2 = "[WARNING] Critical warning: Possible brute-force attack detected."
    threat_level = "HIGH"

# Check account activity
if is_active == False:
    threat_message_2 = "[NOTICE] Account access is currently disabled (Account is inactive)."
    if threat_level != "HIGH":
        threat_level = "LOW"
    recommendation = "Account is disabled. Verify with user before reactivating."
elif is_active == True and failed_attempts < 5:
    if failed_attempts == 0 and password_strength == "STRONG":
        threat_level = "LOW"
        recommendation = "Account posture is healthy. No action required."
    elif password_strength == "WEAK":
        threat_level = "MEDIUM"
        recommendation = "Prompt user to update their weak password."
    else:
        recommendation = "No critical login threat detected. Continue standard monitoring."
else:
    threat_level = "HIGH"
    recommendation = "Investigate the login activity and secure the account immediately."

# Feature 5: Security Analyst Report
print("")
print("========================================")
print("          CYBERGUARD SECURITY REPORT")
print("========================================")
print("")
print("USER INFORMATION")
print("----------------------------------------")
print("Username: " + username)
print("Email: " + email)
print("Age: " + str(age))
print("IP Address: " + ip_address)
print("Account Status: " + account_status_text)
print("")
print("SECURITY ANALYSIS")
print("----------------------------------------")
print("Password Assessment: " + password_strength)
print("Failed Login Attempts: " + str(failed_attempts))
print("Risk Metric Score: " + str(calculated_risk_score))
print("")
print("THREAT DETECTION")
print("----------------------------------------")
if threat_message_1 != "":
    print(threat_message_1)
if threat_message_2 != "":
    print(threat_message_2)
print("")
print("FINAL SECURITY STATUS")
print("----------------------------------------")
print("THREAT LEVEL: " + threat_level)
print("")
print("RECOMMENDATION:")
print(recommendation)
print("")
print("========================================")
print("          END OF SECURITY REPORT")
print("========================================")
