# Python Invoice Parser

## Project Description
The Python Invoice Parser is a beginner-friendly Python project that reads invoice information from a CSV file, validates the invoice data, calculates invoice amounts, and saves the results into JSON files.

## Features
- Reads invoice data from a CSV file.
- Validates invoice information.
- Calculates subtotal, tax amount, and total amount.
- Separates valid and invalid invoices.
- Saves processed results as JSON files.
- Displays invoice processing statistics.

## Project Structure

```text
Python_Invoice_Parser/
│
├── parser.py
├── practice-data.csv
├── README.md
│
├── output/
│   ├── processed_invoices.json
│   └── invalid_invoices.json
│
└── logs/
```

## Technologies Used

- Python 3
- CSV Module
- JSON Module
- OS Module
- DateTime Module
- Visual Studio Code (VS Code)

## How to Run the Project

1. Install Python 3 on your system.
2. Open the project folder in Visual Studio Code.
3. Make sure `practice-data.csv` is available in the project folder.
4. Open the terminal in VS Code.
5. Run the following command:

```bash
python parser.py
```

6. The program will process the invoice data and generate JSON output files inside the output folder.

## Output Summary

The project successfully processed 160 invoices.

| Description | Count |
|---|---:|
| Total Invoices | 160 |
| Valid Invoices | 160 |
| Invalid Invoices | 0 |

### Generated Files
- `processed_invoices.json` – Contains validated invoice records with calculated amounts.
- `invalid_invoices.json` – Contains invoice records that failed validation.

## Project Objective

The objective of this project is to develop a simple invoice processing system using Python. It helps automate invoice data reading, validation, calculations, and result generation.

## Author

Developed as a Python internship project to improve practical programming and problem-solving skills.



## Task 02 – Invoice Validation

### Project Description
This task focuses on validating invoice records using Python.

### Features
- Checks required invoice fields.
- Validates invoice date format.
- Checks positive invoice quantities.
- Validates unit price and tax rate.
- Calculates subtotal, tax amount and total amount using Decimal.

### Validation Testing
Four test cases were created:
1. Valid invoice.
2. Invalid date format.
3. Missing customer code.
4. Zero quantity.

### How to Run Task 02

1. Open the project folder in VS Code.
2. Open the terminal.
3. Run the command:

python validation.py

4. The program displays the validation summary.

### Test Results
- Total Test Cases: 4
- Valid: 1
- Invalid: 3

### Technologies Used
- Python
- CSV
- Decimal
- Datetime

### Evidence

The Evidence folder contains screenshots of:
- Validation code.
- Validation output.
- Validation summary.