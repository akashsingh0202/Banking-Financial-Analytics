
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

CSV_PATH = PROJECT_DIR / "dataset" / "processed" / "accounts.csv"


# =========================================
# 2. CHECK CSV FILE
# =========================================

if not CSV_PATH.exists():
    raise FileNotFoundError(
        f"Accounts CSV not found: {CSV_PATH}"
    )

print("=" * 70)
print("ACCOUNTS CSV TO MYSQL DATA LOADING")
print("=" * 70)

print("\nCSV File:", CSV_PATH)


# =========================================
# 3. READ CSV DATA
# =========================================

accounts_data = []

with open(
    CSV_PATH,
    mode="r",
    encoding="utf-8-sig",
    newline=""
) as file:

    reader = csv.DictReader(file)

    for row in reader:

        account = (
            row["AccountID"],
            row["CustomerID"],
            row["BranchID"],
            row["AccountType"],
            datetime.strptime(
                row["OpeningDate"], "%Y-%m-%d"
            ).date(),
            row["AccountStatus"],
            Decimal(row["CurrentBalance"]),
            row["Currency"]
        )

        accounts_data.append(account)


print("\nTotal CSV Records:", len(accounts_data))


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
        "SELECT COUNT(*) FROM accounts"
    )

    existing_records = cursor.fetchone()[0]

    print(
        "\nExisting MySQL Account Records:",
        existing_records
    )

    if existing_records > 0:
        raise ValueError(
            "Accounts table is not empty. "
            "Import stopped to prevent duplicate records."
        )


    # =========================================
    # 6. INSERT ACCOUNTS DATA
    # =========================================

    insert_query = """
        INSERT INTO accounts (
            AccountID,
            CustomerID,
            BranchID,
            AccountType,
            OpeningDate,
            AccountStatus,
            CurrentBalance,
            Currency
        )
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
    """

    cursor.executemany(
        insert_query,
        accounts_data
    )

    connection.commit()

    print("\nAccount Data Inserted Successfully!")


    # =========================================
    # 7. VERIFY INSERTED RECORDS
    # =========================================

    cursor.execute(
        "SELECT COUNT(*) FROM accounts"
    )

    total_records = cursor.fetchone()[0]

    print("\n" + "=" * 70)
    print("ACCOUNTS DATA LOADING SUMMARY")
    print("=" * 70)

    print("CSV Records:", len(accounts_data))
    print("MySQL Records:", total_records)

    if total_records == len(accounts_data):
        print("\nSTATUS: ACCOUNT DATA LOADED SUCCESSFULLY!")

    else:
        print("\nSTATUS: RECORD COUNT MISMATCH!")


    # =========================================
    # 8. DISPLAY SAMPLE RECORDS
    # =========================================

    cursor.execute("""
        SELECT *
        FROM accounts
        LIMIT 5
    """)

    sample_records = cursor.fetchall()

    print("\nSample Account Records:\n")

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
