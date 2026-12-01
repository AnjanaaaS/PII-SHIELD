# PII Shield 🔐

**A Python-based Personally Identifiable Information (PII) Detection and Redaction System.**

## About the Project

PII Shield is a privacy protection application designed to identify and redact sensitive information from user-provided text.

The application uses Python for backend processing and Streamlit for its interactive web interface.

Its main objective is to help prevent accidental exposure of sensitive personal information.

## Features

- Detection of email addresses
- Detection of phone numbers
- PAN number detection
- Aadhaar number detection
- Password and API key detection
- Automatic redaction of detected information
- Display of detection counts
- Downloadable protected text
- Input validation and error handling
- Clear and reset functionality

## Technologies Used

- Python
- Streamlit
- Regular Expressions (Regex)

## Project Structure

```text
PII-Shield/
│
├── app.py
├── backend.py
├── requirements.txt
├── README.md
├── .gitignore
│
└── detection/
    ├── __init__.py
    └── redactor.py
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Navigate to the project folder

```bash
cd PII-Shield
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the application

```bash
streamlit run app.py
```

The application will open in your browser.

## How It Works

1. The user enters text into the Text Scanner.
2. The frontend sends the text to the backend.
3. The detection module identifies supported PII patterns.
4. Detected information is replaced with redaction labels.
5. The application displays the protected output and detection statistics.
6. The user can download the protected text.

## Project Status

The core application and frontend-backend integration are implemented. Functional testing has been performed on detection, redaction, clean text, downloading, input validation, and clearing results.

## Disclaimer

PII Shield is an educational project and should not be considered a substitute for professional data-loss prevention or security software.

Use synthetic test data. Do not submit real sensitive personal information.

## Contributors

Add your team members' names here.

---

**PII Shield — Protecting Personal Information, One Scan at a Time.**
