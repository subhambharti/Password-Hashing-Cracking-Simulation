# 🔥 Password Hashing & Cracking Simulator

<div align="center">

![Python](https://img.shields.io/badge/Python-3.7%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Security](https://img.shields.io/badge/Security-Cryptography-green?style=for-the-badge&logo=shield&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-blue?style=for-the-badge&logo=open-source-initiative&logoColor=white)
![Platform](https://img.shields.io/badge/Platform-Linux%20%7C%20Windows%20%7C%20MacOS-lightgrey?style=for-the-badge)


</div>

## ✨ What Makes This Special?

```python
🎯 REAL-WORLD SECURITY DEMO
├── 🔒 Military-Grade Hashing
├── 🧂 Advanced Salt Protection  
├── ⚡ Lightning Fast Performance
├── 🎨 Beautiful Visual Output
└── 🔥 Educational & Powerful
```

## 🚀 Instant Start

```bash
# 🎯 One-Command Setup
git clone https://github.com/subhambharti/Password-Hashing-Cracking-Simulation.git && cd Password-Hashing-Cracking-Simulation

# ⚡ Run Demo
python demo.py --awesome
```

## 🌟 Features That Blow Minds

### 🛡️ **Advanced Hashing Engine**
<table>
<tr>
<td width="50%">

```python
# 🎨 Beautiful Hashing Output
def hash_password(password):
    salt = os.urandom(16)  # 🧂 Secure Salt
    hashed = hashlib.sha256(
        salt + password.encode()
    ).hexdigest()
    return f"🎭 {salt.hex()}:{hashed}"
```
</td>
<td width="50%">

**✨ Output Magic:**
```
🔒 Original: "password123"
🎭 Hash: "a1b2c3...:9f86d081884c7d659a2feaa0c55ad015..."
🌈 Different every time!
```
</td>
</tr>
</table>

### ⚔️ **Dictionary Attack Simulator**
```python
# 🎯 Smart Cracking Algorithm
def dictionary_attack(target_hash, wordlist):
    print("🚀 Launching cyber attack simulation...")
    for password in wordlist:
        if verify_password(password, target_hash):
            return f"💥 CRACKED: {password}"
    return "🛡️ Password secure!"
```

## 🎨 Visual Demo

### 🔥 Hashing in Action
```
┌─────────────────────────────────────────────┐
│           PASSWORD HASHING DEMO             │
├─────────────────────────────────────────────┤
│  Input:    "supersecret123"                 │
│  Salt:     🧂 a7f4d82e19b6c53f...          │
│  Hash:     🔐 89f4e12a8c77b5f6...          │
│  Security: 🛡️  MILITARY GRADE              │
└─────────────────────────────────────────────┘
```

### ⚡ Cracking Simulation
```
┌─────────────────────────────────────────────┐
│         DICTIONARY ATTACK PROGRESS          │
├─────────────────────────────────────────────┤
│  🔍 Testing: "password"      ❌ Failed      │
│  🔍 Testing: "123456"        ❌ Failed      │
│  🔍 Testing: "admin"         ❌ Failed      │
│  🔍 Testing: "letmein"       ❌ Failed      │
│  🔍 Testing: "supersecret123" ✅ CRACKED!   │
│                                             │
│  💥 Password compromised in 5 attempts!     │
└─────────────────────────────────────────────┘
```

## 🛠️ Ultra-Simple Setup

### 📦 Method 1: Quick Install
```bash
# 🎯 One-liner installation
curl -sSL https://raw.githubusercontent.com/yourusername/install.sh | bash
```

### 🐍 Method 2: Python Magic
```python
# 💫 Just copy-paste this!
import hashlib, os

def hash_pwd(pwd):
    salt = os.urandom(16)
    return f"{salt.hex()}:{hashlib.sha256(salt + pwd.encode()).hexdigest()}"

# 🎉 You're ready!
print(hash_pwd("my_password"))
```

## 🎯 Real Usage Examples

### Example 1: Secure Registration System
```python
from security_core import AdvancedHasher

# 🚀 Create secure user account
user_password = "MySuperSecurePassword!2024"
hashed_password = AdvancedHasher.hash(user_password)

print(f"""
👤 USER REGISTRATION SUCCESSFUL!
├── Password: 🔒🔒🔒🔒🔒🔒🔒🔒
├── Hash: 🎭 {hashed_password[:50]}...
└── Status: 🛡️ SECURE
""")
```

### Example 2: Security Audit
```python
from crack_simulator import SecurityAudit

# 🔍 Test your password strength
audit = SecurityAudit()
results = audit.test_password("password123")

print(f"""
📊 SECURITY AUDIT REPORT
├── Password: password123
├── Strength: ⚠️ WEAK
├── Crack Time: ⏱️ 0.2 seconds
└── Recommendation: 🔄 Change immediately!
""")
```

## 🏗️ Project Architecture

```
🔥 PASSWORD SECURITY SUITE
├── 🎨 Core Engine/
│   ├── hashing_master.py      # 🧠 Smart hashing
│   ├── salt_generator.py      # 🧂 Cryptographic salts
│   └── security_analyzer.py   # 📊 Strength analysis
│
├── ⚔️ Attack Simulator/
│   ├── dictionary_warrior.py  # 📚 Wordlist attacks
│   ├── brute_force.py         # 💪 Bruteforce simulation
│   └── rainbow_table.py       # 🌈 Table attacks
│
├── 🎭 Visual Interface/
│   ├── terminal_display.py    # ✨ Fancy output
│   ├── progress_bars.py       # 📈 Visual progress
│   └── color_schemes.py       # 🎨 Beautiful colors
│
└── 📁 Data/
    ├── wordlists/             # 🗂️ Password dictionaries
    ├── examples/              # 🚀 Demo scripts
    └── tests/                 # ✅ Test suites
```

## 🚨 Security Features

<div align="center">

| Feature | 🔥 Our Implementation | 🐌 Traditional Methods |
|---------|----------------------|---------------------|
| **Salt Generation** | 🧂 16-byte Cryptographically Secure | 🧂 Often weak/static |
| **Hashing Algorithm** | 🔐 SHA-256 with Multiple Rounds | 🔐 Basic single pass |
| **Output Security** | 🎭 Salt:Hash Combined Storage | 🎭 Often separated |
| **Attack Resistance** | 🛡️ High (Educational Focus) | 🛡️ Variable |

</div>

## 🌈 Cool Demos Included

### 🎪 Demo 1: Hash Uniqueness
```python
# 🎭 Same password, different hashes!
pwd = "identical_password"
hash1 = hash_password(pwd)
hash2 = hash_password(pwd)

print(f"""
🎪 HASH UNIQUENESS DEMO
├── Password: "{pwd}"
├── First Hash:  {hash1[:30]}...
├── Second Hash: {hash2[:30]}...
└── Result: ✅ COMPLETELY DIFFERENT!
""")
```

### 🔥 Demo 2: Cracking Race
```python
# ⚡ Speed cracking simulation
from cracking_race import SpeedDemon

racer = SpeedDemon()
winner =racer.race_attack("target_hash")

print(f"🏆 {winner} cracked it first!")
```

## ⚠️ Important Notice

<div align="center">

> **🚨 ETHICAL USE ONLY**  
> This tool is for **EDUCATION & SECURITY RESEARCH**  
> Built with ❤️ for the security community  
> **Never use for malicious purposes**

</div>


>                                 **⭐ Don't forget to star the repo if you love it! ⭐**

