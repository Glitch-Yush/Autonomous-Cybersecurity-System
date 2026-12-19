# Autonomous Cybersecurity System

A lab-oriented network security assessment dashboard.

## Features
- Network scanning using Nmap
- Web vulnerability scanning using Nikto
- Web technology detection using WhatWeb
- SQLite database integration
- Automated security assessment dashboard

## Technologies
- Python
- Flask
- Nmap
- Nikto
- WhatWeb
- SQLite
- HTML/CSS

## Installation

Install system tools:

sudo apt update
sudo apt install nmap nikto whatweb python3-venv

Create virtual environment:

python3 -m venv .venv
source .venv/bin/activate

Install dependencies:

pip install -r requirements.txt

## Run

python app.py

## Responsible Use

Only scan systems you own or have explicit permission to assess.
