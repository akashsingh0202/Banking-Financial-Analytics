
import csv
import mysql.connector

from pathlib import Path
from getpass import getpass
from datetime import datetime
from decimal import Decimal


# =========================================
# 1. PROJECT PATHS
# =========================================

PROJECT_DIR = Path(__file__).resolve().parents[2]

CSV_PATH = PROJECT_DIR / "dataset" / "processed" / "loans.csv"


# =========================================
# 2. CHECK CSV FILE
# =========================================

if not CSV_PATH.exists():
    raise FileNotFoundError(
        f"Loans CSV not found: {CSV_PATH}"
    )

print("=" * 70)
print("LOANS CSV TO MYSQL DATA LOADING")
print("=" * 70)

print("\nCSV File:", CSV_PATH)


# =========================================
# 3. READ CSV DATA
# =========================================

loans_data = []

with open(
    CSV_PATH,
    mode="r",
    encoding="utf-8-sig",
    newline=""
) as file:

    reader = csv.DictReader(file)

    for row in reader:

        loan = (
            row["LoanID"],
            row["CustomerID"],
            row["AccountID"],
            row["BranchID"],
            row["LoanType"],
            Decimal(row["LoanAmount"]),
            Decimal(row["InterestRate"]),
            int(row["TenureMonths"]),
            datetime.strptime(
                row["ApplicationDate"], "%Y-%m-%d"
            ).date(),
            row["LoanStatus"],
            Decimal(row["EMIAmount"])
        )

        loans_data.append(loan)


print("\nTotal CSV Records:", len(loans_data))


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
        "SELECT COUNT(*) FROM loans"
    )

    existing_records = cursor.fetchone()[0]

    print(
        "\nExisting MySQL Loan Records:",
        existing_records
    )

    if existing_records > 0:
        raise ValueError(
            "Loans table is not empty. "
            "Import stopped to prevent duplicate records."
        )


    # =========================================
    # 6. INSERT LOANS DATA
    # =========================================

    insert_query = """
        INSERT INTO loans (
            LoanID,
            CustomerID,
            AccountID,
            BranchID,
            LoanType,
            LoanAmount,
            InterestRate,
            TenureMonths,
            ApplicationDate,
            LoanStatus,
            EMIAmount
        )
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
    """

    cursor.executemany(
        insert_query,
        loans_data
    )

    connection.commit()

    print("\nLoan Data Inserted Successfully!")


    # =========================================
    # 7. VERIFY INSERTED RECORDS
    # =========================================

    cursor.execute(
        "SELECT COUNT(*) FROM loans"
    )

    total_records = cursor.fetchone()[0]

    print("\n" + "=" * 70)
    print("LOANS DATA LOADING SUMMARY")
    print("=" * 70)

    print("CSV Records:", len(loans_data))
    print("MySQL Records:", total_records)

    if total_records == len(loans_data):
        print("\nSTATUS: LOAN DATA LOADED SUCCESSFULLY!")

    else:
        print("\nSTATUS: RECORD COUNT MISMATCH!")


    # =========================================
    # 8. DISPLAY SAMPLE RECORDS
    # =========================================

    cursor.execute("""
        SELECT *
        FROM loans
        LIMIT 5
    """)

    sample_records = cursor.fetchall()

    print("\nSample Loan Records:\n")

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
