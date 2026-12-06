# Section 1 - Password Strength Analysis

import math, string

common = {"password", "123456", "qwerty", "abc123", "admin"}

def password_meter(pw):
    score = 0
    feedback = []

    if len(pw) >= 8:
        score += 1
    if len(pw) >= 12:
        score += 1
    if score < 8:
        feedback.append("Use atleast 8 characters.")
    
    pool = 0
    if any(c.islower() for c in pw):
        score += 1; pool += 26
    else:
        feedback.append("Add lowercase letters.")
    
    if any(c.isupper() for c in pw):
        score += 1; pool += 26
    else:
        feedback.append("Add uppercase letters.")

    if any(c.isdigit() for c in pw):
        score += 1; pool += 10
    else:
        feedback.append("Add numbers.")
    
    if any(c in string.punctuation for c in pw):
        score += 1; pool += 32
    else:
        feedback.append("Add a special symbol.")

    if pw.lower() in common:
        score = 0
        feedback.append("This is a commonly breached password.")
    

    if score >= 6:
        label = "Strong"
    elif score >= 4:
        label = "Moderate"
    else:
        label = "Weak"

    print(f"Score: {score}/6")

    if feedback:
        print("Feedback:", " ".join(feedback))
    else:
        print("Feedback: Good job!")

for passwords in ["TestPassword123!", "HelloThereWorld!", "weakpass", "Pass123"]:
    password_meter(passwords)