# WebShield: Website Spoofing Simulation & Detection System

## 📌 Overview
**WebShield** is an academic cybersecurity project that combines a safe educational **Website Spoofing Attack Simulation** with a Python-based **Defense Mitigation System** capable of detecting phishing and spoofed URLs using Rule-Based heuristics and Machine Learning.

## 🚀 Project Components
1. **Attack Simulation (`website-spoofing- Detection/Attack_Simulation`)**
   - Educational local login page simulating a well-known service (HTML, CSS, JavaScript, Node.js).
   - Demonstrates how visual deception works and logs dummy credentials locally for awareness.
   - Displays an awareness warning message after submission.

2. **Defense Mitigation System (`website-spoofing- Detection/Defense`)**
   - Python desktop application with Tkinter GUI.
   - **Layer 1: Rule-Based Detection (`checks.py`)**
     - IP address detection (`re`)
     - URL length check (> 75 chars)
     - Suspicious symbols check (`@`, multiple hyphens)
     - Brand spoofing check (`urllib.parse`)
     - HTTPS enforcement check
   - **Layer 2: Machine Learning (`ml_model.py`)**
     - Decision Tree Classifier (`scikit-learn`) trained on extracted URL features to detect suspicious patterns.

## 🛠️ Tech Stack
- **Defense:** Python, Tkinter, scikit-learn, NumPy
- **Attack Simulation:** HTML, CSS, JavaScript, Node.js

## ⚙️ How to Run
### Defense Tool
```bash
pip install scikit-learn numpy
cd "website-spoofing- Detection/Defense"
python main.py
```

### Attack Simulation (Local Educational Demo)
```bash
cd "website-spoofing- Detection/Attack_Simulation"
node server.js
```
Then open `http://localhost:3000` in your browser.

## ⚠️ Disclaimer
The attack simulation was developed strictly for educational and awareness purposes in a local safe environment using dummy data.
