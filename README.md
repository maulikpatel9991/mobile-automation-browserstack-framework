# Mobile Automation BrowserStack Framework

A scalable Mobile Automation Framework built using **Python**, **Pytest**, **Appium**, and **BrowserStack** following the **Page Object Model (POM)** design pattern.

---

## Features

- Android Mobile Automation
- BrowserStack Cloud Execution
- Pytest Framework
- Appium Integration
- YAML Configuration
- Page Object Model (POM)
- Explicit Wait Utilities
- Logging
- Environment-Based Execution
- Cross Platform Support
- CI/CD Ready

---

## Project Structure

```
mobile-automation-browserstack-framework
│
├── config/
│   ├── config.yaml
│   └── config_loader.py
│
├── drivers/
│   └── driver_factory.py
│
├── tests/
│
├── utils/
│
├── logs/
│
├── archive/
│
├── requirements.txt
├── pytest.ini
├── conftest.py
├── .gitignore
└── README.md
```

---

## Prerequisites

- Python 3.10+
- Appium Python Client
- BrowserStack Account
- Git

---

## Installation

Clone the repository

```bash
git clone https://github.com/maulikpatel9991/mobile-automation-browserstack-framework.git

cd mobile-automation-browserstack-framework
```

Install dependencies

```bash
pip install -r requirements.txt
```

---

## Run Tests

### BrowserStack Android

```bash
pytest --env=staging --platform=android --execution=br
```

### BrowserStack iOS

```bash
pytest --env=staging --platform=ios --execution=br
```

### Local Android

```bash
pytest --env=staging --platform=android --execution=local
```

### Local iOS

```bash
pytest --env=staging --platform=ios --execution=local
```

---

## Command Line Arguments

| Argument | Description | Example |
|-----------|-------------|----------|
| --env | Environment | staging |
| --platform | Mobile Platform | android / ios |
| --execution | Execution Mode | local / br |

Example

```bash
pytest --env=staging --platform=android --execution=br
```

---

## Framework Components

- Pytest
- Appium
- BrowserStack
- Selenium
- YAML Configuration
- Driver Factory
- BrowserStack Manager
- Wait Utilities
- Logging Utilities

---

## Reports

Pytest automatically generates test execution results.

Example:

```
logs/
output.json
```

---

## Logging

Execution logs are stored inside:

```
logs/
```

---

## Configuration

Update execution settings inside:

```
config/config.yaml
```

---

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Author

**Maulik Patel**

Python | Appium | Selenium | Pytest | BrowserStack | Mobile Automation