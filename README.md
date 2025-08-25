
# 🕵️ Bug Bounty Tool (GUI Version)

[![Python](https://img.shields.io/badge/Python-3.9%2B-blue)](https://www.python.org/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Status](https://img.shields.io/badge/Status-Active-success.svg)]()
[![Contributions](https://img.shields.io/badge/Contributions-Welcome-orange.svg)]()

A simple yet powerful **Bug Bounty Recon Tool** with a **Tkinter GUI**, built to crawl websites and generate a structured **security report**.
This project is designed for cybersecurity students and researchers who want to learn the basics of web reconnaissance, crawling, and reporting.

---

## 🚀 Features

* 🌐 **Website Crawler** – Recursively explores target domains.
* 🔍 **Form & Script Detection** – Identifies HTML forms, scripts, and other useful components.
* 🕒 **Customizable Settings** – Control depth, delay, and page limits.
* 📊 **Report Generation** – Automatically creates a clean HTML report of findings.
* 🎨 **GUI Interface** – No need to use CLI, just plug and play.

---

## 🛠️ Installation

### 1. Clone Repository

```bash
git clone https://github.com/your-username/bug-bounty-tool.git
cd bug-bounty-tool
```

### 2. Install Requirements

```bash
pip install -r requirements.txt
```

**Requirements file (`requirements.txt`):**

```
requests
beautifulsoup4
```

---

## ▶️ Usage

Run the GUI:

```bash
python gui_bbtool.py
```

1. Enter target URL.
2. Set crawler options (depth, delay, max pages).
3. Click **Start Scan**.
4. Get an **auto-generated HTML report** in the project folder.

---

## 📂 Project Structure

```
bug-bounty-tool/
│── gui_bbtool.py       # GUI entry point
│── bbcore.py           # Core crawler & reporting logic
│── reports/            # Generated reports
│── requirements.txt
│── README.md
```

---

## ⚠️ Disclaimer

This tool is for **educational purposes only**.
Do not use it on systems you don’t own or have explicit permission to test. Unauthorized scanning may be illegal.

---

## 🤝 Contributing

Pull requests are welcome! If you’d like to add new features (like XSS/SQLi testing), feel free to fork and improve.

---

## 📜 License

MIT License © 2025
