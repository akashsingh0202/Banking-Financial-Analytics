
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

CSV_PATH = (
    PROJECT_DIR
    / "dataset"
    / "processed"
    / "cards.csv"
)


# =========================================
# 2. CHECK CSV FILE
# =========================================

if not CSV_PATH.exists():
    raise FileNotFoundError(
        f"Cards CSV not found: {CSV_PATH}"
    )

print("=" * 70)
print("CARDS CSV TO MYSQL DATA LOADING")
print("=" * 70)

print("\nCSV File:", CSV_PATH)


# =========================================
# 3. READ CSV DATA
# =========================================

cards_data = []

with open(
    CSV_PATH,
    mode="r",
    encoding="utf-8-sig",
    newline=""
) as file:

    reader = csv.DictReader(file)

    for row in reader:

        card = (
            row["CardID"],
            row["CustomerID"],
            row["AccountID"],
            row["CardType"],
            datetime.strptime(
                row["IssueDate"], "%Y-%m-%d"
            ).date(),
            int(row["ExpiryYear"]),
            row["CardStatus"],
            Decimal(row["CreditLimit"])
        )

        cards_data.append(card)


print("\nTotal CSV Records:", len(cards_data))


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
        "SELECT COUNT(*) FROM cards"
    )

    existing_records = cursor.fetchone()[0]

    print(
        "\nExisting MySQL Card Records:",
        existing_records
    )

    if existing_records > 0:
        raise ValueError(
            "Cards table is not empty. "
            "Import stopped to prevent duplicate records."
        )


    # =========================================
    # 6. INSERT CARDS DATA
    # =========================================

    insert_query = """
        INSERT INTO cards (
            CardID,
            CustomerID,
            AccountID,
            CardType,
            IssueDate,
            ExpiryYear,
            CardStatus,
            CreditLimit
        )
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
    """

    cursor.executemany(
        insert_query,
        cards_data
    )

    connection.commit()

    print("\nCard Data Inserted Successfully!")


    # =========================================
    # 7. VERIFY INSERTED RECORDS
    # =========================================

    cursor.execute(
        "SELECT COUNT(*) FROM cards"
    )

    total_records = cursor.fetchone()[0]

    print("\n" + "=" * 70)
    print("CARDS DATA LOADING SUMMARY")
    print("=" * 70)

    print("CSV Records:", len(cards_data))
    print("MySQL Records:", total_records)

    if total_records == len(cards_data):
        print("\nSTATUS: CARD DATA LOADED SUCCESSFULLY!")

    else:
        print("\nSTATUS: RECORD COUNT MISMATCH!")


    # =========================================
    # 8. DISPLAY SAMPLE RECORDS
    # =========================================

    cursor.execute("""
        SELECT *
        FROM cards
        LIMIT 5
    """)

    sample_records = cursor.fetchall()

    print("\nSample Card Records:\n")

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
