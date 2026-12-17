import re

def analyze_email(text):
    score = 0
    reasons = []
    lower = text.lower()

    urgency_words = ["urgent", "verify now", "click here", "immediately", "locked", "suspended", "winner", "free money", "claim now"]
    sensitive_words = ["password", "otp", "pin", "card number", "bank details"]

    for word in urgency_words:
        if word in lower:
            score += 15
            reasons.append(f"Urgency word found: {word}")

    for word in sensitive_words:
        if word in lower:
            score += 20
            reasons.append(f"Asking sensitive data: {word}")

    links = re.findall(r"https?://\S+|www\.\S+", lower)
    if links:
        score += 20
        reasons.append(f"Link found: {links[0]}")

    if "bit.ly" in lower or "tinyurl" in lower:
        score += 20
        reasons.append("Short link found, real site is hidden")

    if "http://" in lower:
        score += 10
        reasons.append("Insecure http link, not https")

    if text.count("!") >= 3:
        score += 10
        reasons.append("Too many exclamation marks, pressure tactic")

    if score > 100:
        score = 100

    if score >= 50:
        level = "HIGH"
    elif score >= 25:
        level = "MEDIUM"
    else:
        level = "LOW"

    if not reasons:
        reasons.append("No major red flags found")

    return score, level, reasons

emails = [
    "Hi team, meeting tomorrow at 10 am in classroom. Please bring your notebook.",
    "URGENT! Your bank account will be locked. Verify now, click here http://bit.ly/verify-bank and enter your password and OTP immediately!!!",
    "Congratulations winner! You won free money. Click here to claim now."
]

print("=== Email Risk Analyzer ===")
print("")

for i, email in enumerate(emails, 1):
    score, level, reasons = analyze_email(email)
    print(f"Email {i}: {email}")
    print(f"Risk Score: {score}/100")
    print(f"Risk Level: {level}")
    print("Reasons:")
    for reason in reasons:
        print(f"- {reason}")
    print("")

print("Done")
