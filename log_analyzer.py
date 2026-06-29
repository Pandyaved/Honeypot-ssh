"""
Honeypot Log Analyzer
Author: Ved Pandya
Description: Analyzes honeypot logs to show top IPs, usernames, passwords attempted.
"""

import os
import re
from collections import Counter

LOG_PATH = "logs/honeypot_logs.txt"

def analyze_logs():
    if not os.path.exists(LOG_PATH):
        print("No log file found. Run the honeypot first!")
        return

    ips = []
    usernames = []
    passwords = []
    total_attempts = 0

    with open(LOG_PATH, "r") as f:
        for line in f:
            if "LOGIN ATTEMPT" in line:
                total_attempts += 1
                ip = re.search(r"IP: ([\d.]+)", line)
                user = re.search(r"Username: (\S+)", line)
                pwd = re.search(r"Password: (\S+)", line)
                if ip: ips.append(ip.group(1))
                if user: usernames.append(user.group(1))
                if pwd: passwords.append(pwd.group(1))

    print("\n" + "=" * 50)
    print("       HONEYPOT LOG ANALYSIS - Ved Pandya")
    print("=" * 50)
    print(f"\n📊 Total Login Attempts: {total_attempts}")

    print("\n🔴 Top 10 Attacker IPs:")
    for ip, count in Counter(ips).most_common(10):
        print(f"   {ip:<20} {count} attempts")

    print("\n👤 Top 10 Usernames Tried:")
    for u, count in Counter(usernames).most_common(10):
        print(f"   {u:<20} {count} times")

    print("\n🔑 Top 10 Passwords Tried:")
    for p, count in Counter(passwords).most_common(10):
        print(f"   {p:<20} {count} times")

    print("\n" + "=" * 50)

if __name__ == "__main__":
    analyze_logs()
