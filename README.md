# 🔐 Security Log Analyzer

A Python-based web application for analyzing security event logs, monitoring login activities, and identifying basic security-related patterns.

Built with **Python, Streamlit, and Pandas** as a hands-on cybersecurity learning and portfolio project.

## 📌 Project Overview

The Security Log Analyzer allows users to upload CSV security logs or explore sample log data through an interactive dashboard.

It processes security events, displays important statistics, and provides a visual overview of login activities.

## ✨ Current Features

- **CSV Log Upload** – Upload security event logs in CSV format.
- **Sample Log Data** – Explore the application using included sample logs.
- **Data Validation** – Check whether uploaded logs contain the required columns.
- **Data Cleaning** – Standardize event types and remove invalid records.
- **Security Overview** – Display total events, failed logins, successful logins, and unique IP addresses.
- **Event Distribution** – Visualize security event counts through a bar chart.
- **Interactive Dashboard** – View processed security logs in a web interface.

## 📸 Application Screenshots

### Security Dashboard Overview

![Security Log Analyzer Dashboard](screenshots/dashboard-overview.png)

### Brute-Force Detection

![Potential Brute-Force Activity](screenshots/brute-force-detection.png)

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Streamlit | Web application framework |
| Pandas | Data processing and analysis |
| Git & GitHub | Version control and project hosting |

## 📂 Project Structure

```text
Security-Log-Analyzer/
│
├── data/
│   └── sample_logs.csv
│
├── reports/
│
├── src/
│   ├── __init__.py
│   ├── detection.py
│   └── log_parser.py
│
├── app.py
├── requirements.txt
├── .gitignore
└── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/Maakkuu1/Security-Log-Analyzer.git
```

### 2. Navigate to the project directory

```bash
cd Security-Log-Analyzer
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

### 4. Activate the virtual environment

**Windows PowerShell:**

```powershell
.\.venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the application

```bash
python -m streamlit run app.py
```

Open the local URL displayed in your terminal, usually:

```text
http://localhost:8501
```

## 📄 CSV Log Format

The application currently expects these required columns:

| Column | Description |
|---|---|
| timestamp | Date and time of the security event |
| source_ip | IP address associated with the event |
| username | Account involved in the event |
| event_type | Type of security event |

Example:

```csv
timestamp,source_ip,username,event_type
2026-12-01 08:30:00,192.168.1.10,admin,LOGIN_SUCCESS
2026-12-01 08:35:00,192.168.1.15,user1,LOGIN_FAILED
```

## 🎯 Project Objectives

- Strengthen Python programming and file-handling skills.
- Practice data processing and analysis using Pandas.
- Understand security event logs and authentication activities.
- Develop practical cybersecurity and SOC-related investigation skills.
- Build a portfolio project demonstrating programming and cybersecurity fundamentals.

## 🚧 Future Improvements

Planned features include:

- [ ] Advanced failed-login detection
- [ ] Suspicious IP address identification
- [ ] Multiple failed login attempt detection
- [ ] Filtering and searching security events
- [ ] Detection alerts and severity classification
- [ ] Exportable security analysis reports
- [ ] Improved dashboard visualizations

## 📚 Learning Focus

This project is being developed as a practical learning exercise in Python programming, security log analysis, and Security Operations Center (SOC) fundamentals.

## 👨‍💻 Author

**Maakkuu1**

GitHub: [@Maakkuu1](https://github.com/Maakkuu1)

---

*This project is actively being developed. Features and documentation may change as development progresses.*