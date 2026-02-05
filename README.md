# PC Richard Login Test Automation

A Python-based test automation framework for testing the PC Richard login functionality using Selenium WebDriver, pytest, Docker, and Jenkins CI/CD.

## 🎯 Project Overview

This project implements automated testing for the PC Richard & Son website login functionality, Specifically, it focuses on testing the login function's capabilities when incorrect usernames and passwords are entered. It uses the Page Object Model (POM) design pattern to ensure maintainable and scalable test automation.

### Features

-   ✅ Page Object Model implementation
-   ✅ Selenium WebDriver 4.40.0 integration
-   ✅ pytest test framework
-   ✅ Docker containerization
-   ✅ Jenkins CI/CD pipeline ready
-   ✅ Explicit waits for reliable test execution

## 🛠 Tech Stack

-   **Python**: 3.13
-   **Selenium WebDriver**: 4.40.0
-   **pytest**: 9.0.2
-   **Docker**: Latest
-   **Jenkins**: Latest

## 📁 Project Structure

```
pcRichLoginCICd/
├── .venv/                      # Virtual environment
├── pages/
│   ├── data.py                 # Test data (credentials)
│   ├── locators.py             # Element locators
│   └── methods.py              # Page Object Model classes
├── test/
│   ├── test_login.py           # Login test cases
│   └── conftest.py             # pytest fixtures
├── docker-compose.yml          # Docker Compose configuration
├── Dockerfile                  # Docker image definition
├── Jenkinsfile                 # Jenkins pipeline configuration
└── requirements.txt            # Python dependencies
```

## 📦 Prerequisites

-   Python 3.13 or higher
-   Docker Desktop
-   Jenkins (optional, for CI/CD)
-   Chrome/Firefox browser
-   Git

## 🚀 Installation

### 1. Clone the Repository

```bash
git clone <repository-url>
cd pcRichLoginCICd
```

### 2. Create Virtual Environment

```bash
python -m venv .venv
```

### 3. Activate Virtual Environment

```bash
source .venv/bin/activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

## ⚙️ Configuration

### requirements.txt

```txt
selenium==4.40.0
pytest==9.0.2
webdriver-manager==4.0.2
```
## 🧪 Running Tests

### Run All Tests

```bash
pytest test/
```
### Run with Verbose Output

```bash
pytest -v test/
```

### Generate HTML Report

```bash
pytest --html=report.html test/
```


## 🐛 Troubleshooting

### Common Issues

**Chrome Driver Issues:**

```bash
pip install --upgrade webdriver-manager
```
**Timeout Errors:**

-   Increase wait time in `methods.py`
-   Check element locators

**Docker Issues:**

```bash
docker-compose down -v
docker-compose up --build
```
