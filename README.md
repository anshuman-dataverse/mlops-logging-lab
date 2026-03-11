# 🫀 MLOps Logging Lab – Heart Disease Dataset Analysis

This project is my custom implementation of the **MLOps Logging Lab**, where I built a complete Python logging pipeline using a real-world dataset (`heart.csv`).  
The goal of this lab is to demonstrate **professional MLOps engineering practices**, modular project structure, structured JSON logging, exception-safe data loading, testing, and flexible run configuration.

## 🚀 Project Overview

Our architecture includes:

- Custom logger configuration with **Standard Text and JSON format options**
- Console + file logging using handlers
- `argparse` integration for dynamic runtime configuration
- Configuration management decoupled from code (`config.yaml`)
- Exception-safe CSV loading  
- Full unit test coverage (`pytest`)
- Numeric column analysis with detailed debug logs

The project analyzes the **Heart Disease dataset**, computing summary statistics and logging the full execution pipeline.

---

## 📁 Project Structure

```
Experiment_Tracking_Logging_Lab/
│
├── app/
│   ├── logger_config.py      # Logger setup (text & JSON formatters)
│   ├── data_loader.py        # Safe CSV loading with exception logging
│   └── analyzer.py           # Numeric column analysis with debug logs
│
├── tests/
│   ├── test_data_loader.py   # Pytest units for data loading
│   └── test_analyzer.py      # Pytest units for analytics functions
│
├── logs/
│   ├── app.log               # Automatically generated standard text log
│   └── app.json              # Automatically generated structured JSON log
│
├── config.yaml               # Default system configuration 
├── requirements.txt          # Python dependencies
├── heart.csv                 # Heart disease dataset (real dataset)
└── main.py                   # Application entry point
```

---

## 🔧 How to Run

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Run the application with default configuration (`config.yaml`):

```bash
python main.py
```

### Advanced Execution (CLI Arguments)
You can dynamically override settings:

```bash
# Set customized log level and format
python main.py --log_level INFO --log_format json

# Change the target dataset
python main.py --data_path alternate_heart.csv

# Output the help dialog for all commands
python main.py --help
```

---

## ✅ Running Tests

Ensure robust functionality by running the core unit tests:

```bash
pytest tests/ -v
```

---

## 📊 Example Output

<img width="1906" height="822" alt="image" src="https://github.com/user-attachments/assets/c4ed167b-32e7-4ee5-b2f7-abf8502dfeda" />

```
age -> mean: 54.366, max: 77.000
sex -> mean: 0.683, max: 1.000
cp -> mean: 0.967, max: 3.000
...
target -> mean: 0.545, max: 1.000
```

### The Logs include:
* Auto-generated structured `{json}` tracking 
* Dataset loading steps and shape verification
* Detailed calculations for each analyzed column
* Summary of results and Caught Exceptions

---

## 🧠 What This Lab Demonstrates

* How to configure a **real MLOps logging pipeline** in Python
* How to enforce code decoupling (logic vs configuration vs arguments)
* How to use PyTest to evaluate core components
* How to format logs for centralized ingestor ingestion (e.g. ELK Stack)

---

## 📘 Dataset Information

**Dataset:** Heart Disease Data ([UCI Machine Learning Repository])
**Features include:**
* Age, sex, chest pain type, cholesterol
* Resting blood pressure, max heart rate
* Target (heart disease presence)
