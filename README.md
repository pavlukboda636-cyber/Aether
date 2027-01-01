# Aether-1

AI-assisted process monitoring and network threat detection tool written in Python.

## Features
- **Network & Process Scanner (network_scanner.py)**: Monitors active connections using psutil, tracks parent processes (parent_name), and flags suspicious paths (e.g., Temp, fake svchost.exe or explorer.exe).
- **AI Threat Analyst (ai_analyst.py)**: Evaluates suspicious processes via the Gemini API with smart retry logic for 429 and 503 errors.
- **Safe Firewall Controller (firewall_controller.py)**: Supports Dry Run mode to safely preview netsh advfirewall block rules without modifying the system.
- **Desktop GUI (gui.py)**: Displays real-time events and verdicts from the local log stream.

## Quick Start
1. Clone the repository:
   `bash
   git clone [https://github.com/pavlukboda636-cyber/Aether.git](https://github.com/pavlukboda636-cyber/Aether.git)
   cd Aether
