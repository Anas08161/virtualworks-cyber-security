# Task 3: Email Risk Analyzer

## What it does
Checks an email text and gives Risk Score out of 100.
Risk Level is LOW, MEDIUM, or HIGH with reasons.

## How to run
python email_analyzer.py

## What it checks
Urgency words like urgent, verify now, click here
Sensitive words like password, OTP, PIN
Suspicious links like bit.ly and http links
Pressure tactics like too many exclamation marks

## Output example
Email 1 Risk Level: LOW
Email 2 Risk Level: HIGH
Email 3 Risk Level: MEDIUM

## Safety
Uses only sample emails. No real email or password is used.
