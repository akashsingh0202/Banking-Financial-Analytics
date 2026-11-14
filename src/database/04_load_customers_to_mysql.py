
import csv
import mysql.connector

from pathlib import Path
from getpass import getpass
from datetime import datetime


# =========================================
# 1. PROJECT PATHS
# =========================================

PROJECT_DIR = Path(__file__).resolve().parents[2]

CSV_PATH = PROJECT_DIR / "dataset" / "processed" / "customers.csv"


# =========================================
# 2. CHECK CSV FILE
# =========================================

if not CSV_PATH.exists():
    raise FileNotFoundError(
        f"Customers CSV not found: {CSV_PATH}"
    )

print("=" * 70)
print("CUSTOMERS CSV TO MYSQL DATA LOADING")
print("=" * 70)

print("\nCSV File:", CSV_PATH)


# =========================================
# 3. READ CSV DATA
# =========================================

customers_data = []

with open(
    CSV_PATH,
    mode="r",
    encoding="utf-8-sig",
    newline=""
) as file:

    reader = csv.DictReader(file)

    for row in reader:

        customer = (
            row["CustomerID"],
            row["CustomerName"],
            int(row["Age"]),
            row["Gender"],
            row["City"],
            row["State"],
            row["CustomerSegment"],
            datetime.strptime(
                row["JoinDate"], "%Y-%m-%d"
            ).date()
        )

        customers_data.append(customer)


print("\nTotal CSV Records:", len(customers_data))


# =========================================
# 4. CONNECT TO MYSQL
# =========================================

password = getpass("Enter MySQL root password: ")

connection = None
cursor = None

try:

    connection = mysql.connector.connect(
        host="localhost",
        port=3306,
        user="root",
        password=password,
        database="banking_financial_analytics"
    )

    cursor = connection.cursor()

    print("\nSuccessfully Connected to MySQL!")


    # =========================================
    # 5. CHECK EXISTING RECORDS
    # =========================================

    cursor.execute(
        "SELECT COUNT(*) FROM customers"
    )

    existing_records = cursor.fetchone()[0]

    print(
        "\nExisting MySQL Customer Records:",
        existing_records
    )

    if existing_records > 0:
        raise ValueError(
            "Customers table is not empty. "
            "Import stopped to prevent duplicate records."
        )


    # =========================================
    # 6. INSERT CUSTOMERS DATA
    # =========================================

    insert_query = """
        INSERT INTO customers (
            CustomerID,
            CustomerName,
            Age,
            Gender,
            City,
            State,
            CustomerSegment,
            JoinDate
        )
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
    """

    cursor.executemany(
        insert_query,
        customers_data
    )

    connection.commit()

    print("\nCustomer Data Inserted Successfully!")


    # =========================================
    # 7. VERIFY INSERTED RECORDS
    # =========================================

    cursor.execute(
        "SELECT COUNT(*) FROM customers"
    )

    total_records = cursor.fetchone()[0]

    print("\n" + "=" * 70)
    print("CUSTOMERS DATA LOADING SUMMARY")
    print("=" * 70)

    print("CSV Records:", len(customers_data))
    print("MySQL Records:", total_records)

    if total_records == len(customers_data):
        print("\nSTATUS: CUSTOMER DATA LOADED SUCCESSFULLY!")

    else:
        print("\nSTATUS: RECORD COUNT MISMATCH!")


    # =========================================
    # 8. DISPLAY SAMPLE RECORDS
    # =========================================

    cursor.execute("""
        SELECT *
        FROM customers
        LIMIT 5
    """)

    sample_records = cursor.fetchall()

    print("\nSample Customer Records:\n")

    for record in sample_records:
        print(record)


except Exception as error:

    if connection and connection.is_connected():
        connection.rollback()

    print("\nERROR:", error)
    print("Transaction Rolled Back.")


finally:

    if cursor:
        cursor.close()

    if connection and connection.is_connected():
        connection.close()

        print("\nMySQL Connection Closed.")
