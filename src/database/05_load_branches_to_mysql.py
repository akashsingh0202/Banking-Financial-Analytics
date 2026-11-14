
import csv
import mysql.connector

from pathlib import Path
from getpass import getpass
from datetime import datetime


# =========================================
# 1. PROJECT PATHS
# =========================================

PROJECT_DIR = Path(__file__).resolve().parents[2]

CSV_PATH = PROJECT_DIR / "dataset" / "processed" / "branches.csv"


# =========================================
# 2. CHECK CSV FILE
# =========================================

if not CSV_PATH.exists():
    raise FileNotFoundError(
        f"Branches CSV not found: {CSV_PATH}"
    )

print("=" * 70)
print("BRANCHES CSV TO MYSQL DATA LOADING")
print("=" * 70)

print("\nCSV File:", CSV_PATH)


# =========================================
# 3. READ CSV DATA
# =========================================

branches_data = []

with open(
    CSV_PATH,
    mode="r",
    encoding="utf-8-sig",
    newline=""
) as file:

    reader = csv.DictReader(file)

    for row in reader:

        branch = (
            row["BranchID"],
            row["BranchName"],
            row["City"],
            row["State"],
            row["Region"],
            row["BranchType"],
            datetime.strptime(
                row["OpenedDate"], "%Y-%m-%d"
            ).date()
        )

        branches_data.append(branch)


print("\nTotal CSV Records:", len(branches_data))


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
        "SELECT COUNT(*) FROM branches"
    )

    existing_records = cursor.fetchone()[0]

    print(
        "\nExisting MySQL Branch Records:",
        existing_records
    )

    if existing_records > 0:
        raise ValueError(
            "Branches table is not empty. "
            "Import stopped to prevent duplicate records."
        )


    # =========================================
    # 6. INSERT BRANCHES DATA
    # =========================================

    insert_query = """
        INSERT INTO branches (
            BranchID,
            BranchName,
            City,
            State,
            Region,
            BranchType,
            OpenedDate
        )
        VALUES (%s, %s, %s, %s, %s, %s, %s)
    """

    cursor.executemany(
        insert_query,
        branches_data
    )

    connection.commit()

    print("\nBranch Data Inserted Successfully!")


    # =========================================
    # 7. VERIFY INSERTED RECORDS
    # =========================================

    cursor.execute(
        "SELECT COUNT(*) FROM branches"
    )

    total_records = cursor.fetchone()[0]

    print("\n" + "=" * 70)
    print("BRANCHES DATA LOADING SUMMARY")
    print("=" * 70)

    print("CSV Records:", len(branches_data))
    print("MySQL Records:", total_records)

    if total_records == len(branches_data):
        print("\nSTATUS: BRANCH DATA LOADED SUCCESSFULLY!")

    else:
        print("\nSTATUS: RECORD COUNT MISMATCH!")


    # =========================================
    # 8. DISPLAY SAMPLE RECORDS
    # =========================================

    cursor.execute("""
        SELECT *
        FROM branches
        LIMIT 5
    """)

    sample_records = cursor.fetchall()

    print("\nSample Branch Records:\n")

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
