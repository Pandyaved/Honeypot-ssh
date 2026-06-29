# 🍯 SSH Honeypot

**A cybersecurity project that simulates a fake SSH server to detect and log unauthorized login attempts.**

> Built by [Ved Pandya](https://github.com/Pandyaved) | B.Tech Cyber Security | Parul University

---

## 📌 What is a Honeypot?

A honeypot is a **decoy system** designed to attract attackers. It mimics a real SSH server, luring attackers into attempting logins — while secretly logging every attempt including their **IP address, username, and password**.

This is widely used in real-world cybersecurity for:
- Threat intelligence gathering
- Attack pattern analysis
- Early warning systems

---

## ⚙️ Features

- 🔴 Captures attacker **IP address, username & password** in real time
- 📁 Saves all logs to `logs/honeypot_logs.txt`
- 📊 Built-in **Log Analyzer** to show top IPs, usernames, passwords
- 🔒 Uses **Paramiko** to simulate a real SSH server
- 🧵 Multi-threaded — handles multiple attackers simultaneously
- 🪟 Works on **Windows, Linux, and macOS**

---

## 🛠️ Tech Stack

| Tool | Purpose |
|------|---------|
| Python 3 | Core language |
| Paramiko | SSH server simulation |
| Socket | Network connections |
| Threading | Handle multiple connections |
| Logging | Save attack logs |

---

## 🚀 Setup & Run

### 1. Clone the repository
```bash
git clone https://github.com/Pandyaved/ssh-honeypot
cd ssh-honeypot
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Start the honeypot
```bash
python ssh_honeypot.py
```

### 4. Analyze captured logs
```bash
python log_analyzer.py
```

---

## 📋 Sample Output

**Honeypot running:**
```
============================================================
        SSH HONEYPOT STARTED - Ved Pandya
============================================================
Listening on 0.0.0.0:2222
Logs saved to: logs/honeypot_logs.txt
Waiting for attackers... Press Ctrl+C to stop.
============================================================
2026-06-29 10:23:11 [INFO] NEW CONNECTION | IP: 192.168.1.5 | Port: 54321
2026-06-29 10:23:12 [INFO] LOGIN ATTEMPT | IP: 192.168.1.5 | Username: root | Password: 123456
2026-06-29 10:23:13 [INFO] LOGIN ATTEMPT | IP: 192.168.1.5 | Username: admin | Password: admin
```

**Log Analyzer output:**
```
==================================================
       HONEYPOT LOG ANALYSIS - Ved Pandya
==================================================
📊 Total Login Attempts: 142

🔴 Top 10 Attacker IPs:
   192.168.1.5          87 attempts
   10.0.0.23            55 attempts

👤 Top 10 Usernames Tried:
   root                 98 times
   admin                32 times

🔑 Top 10 Passwords Tried:
   123456               45 times
   password             38 times
==================================================
```

---

## 📁 Project Structure

```
ssh-honeypot/
├── ssh_honeypot.py      # Main honeypot server
├── log_analyzer.py      # Log analysis tool
├── requirements.txt     # Python dependencies
├── logs/
│   └── honeypot_logs.txt  # Attack logs (auto-generated)
└── README.md
```

---

## ⚠️ Disclaimer

This tool is built for **educational purposes only**. Only run this on your **own network or system**. Do not use against systems you do not own or have permission to test.

---

## 🎯 Skills Demonstrated

- Network socket programming
- SSH protocol understanding
- Threat intelligence & logging
- Multi-threaded server design
- Cybersecurity defensive techniques

---

## 📬 Connect

- GitHub: [github.com/Pandyaved](https://github.com/Pandyaved)
- LinkedIn: [linkedin.com/in/ved-pandya-2b32bb387](https://linkedin.com/in/ved-pandya-2b32bb387)
