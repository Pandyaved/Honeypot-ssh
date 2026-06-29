# Honeypot-ssh
🍯 SSH Honeypot
A cybersecurity project that simulates a fake SSH server to detect and log unauthorized login attempts.
Built by Ved Pandya | B.Tech Cyber Security | Parul University
📌 What is a Honeypot?
A honeypot is a decoy system designed to attract attackers. It mimics a real SSH server, luring attackers into attempting logins — while secretly logging every attempt including their IP address, username, and password.
This is widely used in real-world cybersecurity for:
Threat intelligence gathering
Attack pattern analysis
Early warning systems
⚙️ Features
🔴 Captures attacker IP address, username & password in real time
📁 Saves all logs to logs/honeypot_logs.txt
📊 Built-in Log Analyzer to show top IPs, usernames, passwords
🔒 Uses Paramiko to simulate a real SSH server
🧵 Multi-threaded — handles multiple attackers simultaneously
🪟 Works on Windows, Linux, and macOS
🛠️ Tech Stack
Tool
Purpose
Python 3
Core language
Paramiko
SSH server simulation
Socket
Network connections
Threading
Handle multiple connections
Logging
Save attack logs
🚀 Setup & Run
1. Clone the repository
Bash
2. Install dependencies
Bash
3. Start the honeypot
Bash
4. Analyze captured logs
Bash
📋 Sample Output
Honeypot running:
Code
Log Analyzer output:
Code
📁 Project Structure
Code
⚠️ Disclaimer
This tool is built for educational purposes only. Only run this on your own network or system. Do not use against systems you do not own or have permission to test.
🎯 Skills Demonstrated
Network socket programming
SSH protocol understanding
Threat intelligence & logging
Multi-threaded server design
Cybersecurity defensive techniques
📬 Connect
GitHub: github.com/Pandyaved
LinkedIn: linkedin.com/in/ved-pandya-2b32bb387