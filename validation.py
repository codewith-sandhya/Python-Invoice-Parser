import csv
import json
import os
from decimal import Decimal
from datetime import datetime

INPUT_FILE = "validation-test-data.csv"
OUTPUT_FOLDER = "output"
LOG_FOLDER = "logs"

os.makedirs(OUTPUT_FOLDER, exist_ok=True)
os.makedirs(LOG_FOLDER, exist_ok=True)

def read_test_data():
    try:
        with open(INPUT_FILE, "r", newline="") as file:
            print("Reading file:", os.path.abspath(INPUT_FILE))
            reader = csv.DictReader(file)

            print("CSV Header:", reader.fieldnames)

            return list(reader)

    except FileNotFoundError:
        print("Test data file not found!")
        return []
    
def validate_invoice(invoice):
    errors = []

    required_fields = [
        "invoice_id",
        "date",
        "customer_code",
        "quantity",
        "unit_price",
        "tax_rate"
    ]
    for field in required_fields:
        if not invoice.get(field):
            errors.append(f"Missing {field}")

    if invoice.get("date"):
        try:
            datetime.strptime(invoice["date"], "%d-%m-%Y")
        except (ValueError, TypeError):
            errors.append("Invalid date format")

    try:
        quantity = Decimal(invoice["quantity"])
        if quantity <= 0:
            errors.append("Quantity must be positive")
    except Exception:
        errors.append("Invalid quantity")

    try:
        unit_price = Decimal(invoice["unit_price"])
        if unit_price < 0:
            errors.append("Unit price cannot be negative")
    except Exception:
        errors.append("Invalid unit price")

    try:
        tax_rate = Decimal(invoice["tax_rate"])
        if tax_rate < 0:
            errors.append("Tax rate cannot be negative")
    except Exception:
        errors.append("Invalid tax rate")

    return errors


def calculate_invoice(invoice):
    quantity = Decimal(invoice["quantity"])
    unit_price = Decimal(invoice["unit_price"])
    tax_rate = Decimal(invoice["tax_rate"])

    subtotal = quantity * unit_price
    tax_amount = subtotal * tax_rate / Decimal("100")
    total_amount = subtotal + tax_amount

    return {
        "subtotal": subtotal,
        "tax_amount": tax_amount,
        "total_amount": total_amount
    }


def run_validation():
    invoices = read_test_data()

    total = len(invoices)
    valid = 0
    invalid = 0

    for invoice in invoices:
        errors = validate_invoice(invoice)

        if errors:
            invalid += 1
            print(invoice["invoice_id"], "INVALID:", errors)

        else:
            valid += 1
            amounts = calculate_invoice(invoice)

            print(invoice["invoice_id"], "VALID")
            print("Invoice Amounts:", amounts)

    print("\nValidation Summary")
    print("Total Invoices:", total)
    print("Valid Invoices:", valid)
    print("Invalid Invoices:", invalid)


if __name__ == "__main__":
    run_validation()

