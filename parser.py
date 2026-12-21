import csv
import json
import os
from datetime import datetime

INPUT_FILE =  "practice-data.csv"
OUTPUT_FOLDER = "output"
LOG_FOLDER = "logs"

os.makedirs(OUTPUT_FOLDER, exist_ok=True)
os.makedirs(LOG_FOLDER, exist_ok=True)

def read_csv_file():
    try:
        with open(INPUT_FILE, "r") as file:
            reader = csv.DictReader(file, delimiter="\t")

            print("CSV Headers:", reader.fieldnames)

            data = list(reader)

        return data

    except FileNotFoundError:
        print("Error: CSV file not found!")
        return []

    
def validate_invoice(invoice):
    required_fields = [
        "invoice_id",
        "date",
        "customer_code",
        "quantity",
        "unit_price",
        "tax_rate"
    ]

    for field in required_fields:
        if not invoice.get(field) or not invoice[field].strip():
            return False, f"Missing value: {field}"


    try:
        datetime.strptime(invoice["date"], "%d-%m-%Y")
    except ValueError:
        return False, "Invalid date format"   

    try:
        int(invoice["quantity"])
    except ValueError:
        return False, "Quantity must be an integer"
    
    try:
        float(invoice["unit_price"])
    except ValueError:
        return False, "Unit price must be numeric"

    try:
        float(invoice["tax_rate"])
    except ValueError:
        return False, "Tax rate must be numeric"

    
    return True, "Valid invoice"  

def process_invoices(data):
    valid_invoices = []
    invalid_invoices = []

    for invoice in data:
        is_valid, message = validate_invoice(invoice)

        if is_valid:
            valid_invoices.append(invoice)
        else:
            invalid_invoices.append({
                "invoice": invoice,
                "error": message
            })

    return valid_invoices, invalid_invoices  

def calculate_invoice(invoice):
    quantity = int(invoice["quantity"])
    unit_price = float(invoice["unit_price"])
    tax_rate = float(invoice["tax_rate"])

    subtotal = quantity * unit_price
    tax_amount = subtotal * tax_rate / 100
    total_amount = subtotal + tax_amount

    invoice["subtotal"] = round(subtotal, 2)
    invoice["tax_amount"] = round(tax_amount, 2)
    invoice["total_amount"] = round(total_amount, 2)

    return invoice

def calculate_all_invoices(valid_invoices):
    processed_invoices = []

    for invoice in valid_invoices:
        processed_invoice = calculate_invoice(invoice)
        processed_invoices.append(processed_invoice)

    return processed_invoices


def save_json_file(data, filename):
    output_path = os.path.join(OUTPUT_FOLDER, filename)

    with open(output_path, "w") as file:
        json.dump(data, file, indent=4)

    print(f"File saved successfully: {output_path}")


def write_log(message):
    log_file = os.path.join(LOG_FOLDER, "parser.log")

    with open(log_file, "a") as file:
        file.write(f"{datetime.now()} - {message}\n")


if __name__ == "__main__":

    print("Starting Invoice Parser...")

    # Step 1: Read CSV file
    invoices = read_csv_file()

    if not invoices:
        print("No invoice data found.")
        write_log("No invoice data found.")

    else:
        # Step 2: Validate invoices
        valid_invoices, invalid_invoices = process_invoices(invoices)

        # Step 3: Calculate invoice amounts
        processed_invoices = calculate_all_invoices(valid_invoices)

        # Step 4: Save valid invoices
        save_json_file(processed_invoices, "processed_invoices.json")

        # Step 5: Save invalid invoices
        save_json_file(invalid_invoices, "invalid_invoices.json")

        # Step 6: Write log
        write_log(f"Total invoices: {len(invoices)}")
        write_log(f"Valid invoices: {len(valid_invoices)}")
        write_log(f"Invalid invoices: {len(invalid_invoices)}")

        print(f"Total Invoices: {len(invoices)}")
        print(f"Valid Invoices: {len(valid_invoices)}")
        print(f"Invalid Invoices: {len(invalid_invoices)}")

        print("Invoice Parser completed successfully!")
