import csv
import json
from pathlib import Path

DATA_FOLDER = Path(__file__).resolve().parent

# 1. Read structured data from CSV
with open(DATA_FOLDER / "customers.csv", "r", newline="",
          encoding="utf-8") as file:
    customers = list(csv.DictReader(file))

# 2. Read unstructured data from text file
with open(DATA_FOLDER / "reviews.txt", "r",
          encoding="utf-8") as file:
    reviews = file.read()

# 3. Read semi-structured data from JSON
with open(DATA_FOLDER / "transactions.json", "r",
          encoding="utf-8") as file:
    transactions = json.load(file)

print("=" * 50)
print("ONLINE SHOPPING WEBSITE DATA ANALYSIS")
print("=" * 50)

print("\n1. STRUCTURED DATA (CSV)")
print("Customer records:", len(customers))
for customer in customers:
    print(customer)

print("\n2. UNSTRUCTURED DATA (TEXT)")
print("Product reviews:")
print(reviews)

print("\n3. SEMI-STRUCTURED DATA (JSON)")
print("Transaction records:", len(transactions))
for transaction in transactions:
    print(transaction)

# Compare storage requirements
print("\n4. STORAGE REQUIREMENTS")
print("CSV: Tabular rows and columns with consistent fields.")
print("JSON: Key-value pairs with flexible, nested structures.")
print("Text: Free-form content with no fixed tabular structure.")

# Explain ease of analysis
print("\n5. EASE OF ANALYSIS")
print("CSV is generally easiest for tabular analysis because")
print("its rows and columns have a consistent structure.")
print("JSON is also easy to process using a JSON parser.")
print("Text reviews need extra processing for deeper analysis.")

print("\nProgram executed successfully.")
