# Task 2 - Port Status Checker

## What it does
Checks if ports are OPEN or CLOSED on 127.0.0.1 only.

## How to run
python port_checker.py

## Ports checked
22, 80, 443, 3306, 8000, 8080

## Output example
Port 22: CLOSED
Port 80: CLOSED
Port 443: CLOSED
Port 3306: CLOSED
Port 8000: CLOSED
Port 8080: CLOSED

## Safety
Only scans 127.0.0.1, own device. Never scan other IPs without permission.
