
import csv
import mysql.connector

from pathlib import Path
from getpass import getpass


# =========================================
# 1. PROJECT PATHS
# =========================================

PROJECT_DIR = Path(__file__).resolve().parents[2]

DATASET_DIR = PROJECT_DIR / "dataset" / "processed"


# =========================================
# 2. TABLE CONFIGURATION
# =========================================

TABLES = {
    "branches": {
        "csv": "branches.csv",
        "primary_key": "BranchID"
    },
    "customers": {
        "csv": "customers.csv",
        "primary_key": "CustomerID"
    },
    "accounts": {
        "csv": "accounts.csv",
        "primary_key": "AccountID"
    },
    "transactions": {
        "csv": "transactions.csv",
        "primary_key": "TransactionID"
    },
    "loans": {
        "csv": "loans.csv",
        "primary_key": "LoanID"
    },
    "cards": {
        "csv": "cards.csv",
        "primary_key": "CardID"
    }
}


# =========================================
# 3. FOREIGN KEY CONFIGURATION
# =========================================

FOREIGN_KEYS = [
    ("accounts", "CustomerID", "customers", "CustomerID"),
    ("accounts", "BranchID", "branches", "BranchID"),

    ("transactions", "AccountID", "accounts", "AccountID"),

    ("loans", "CustomerID", "customers", "CustomerID"),
    ("loans", "AccountID", "accounts", "AccountID"),
    ("loans", "BranchID", "branches", "BranchID"),

    ("cards", "CustomerID", "customers", "CustomerID"),
    ("cards", "AccountID", "accounts", "AccountID")
]


# =========================================
# 4. READ CSV RECORD COUNTS
# =========================================

csv_counts = {}

print("=" * 75)
print("BANKING FINANCIAL ANALYTICS - MYSQL VALIDATION")
print("=" * 75)

print("\nREADING CSV RECORD COUNTS...\n")

for table_name, details in TABLES.items():

    csv_path = DATASET_DIR / details["csv"]

    if not csv_path.exists():
        raise FileNotFoundError(
            f"CSV file not found: {csv_path}"
        )

    with open(
        csv_path,
        mode="r",
        encoding="utf-8-sig",
        newline=""
    ) as file:

        reader = csv.DictReader(file)

        total_records = sum(1 for row in reader)

    csv_counts[table_name] = total_records

    print(f"{table_name.upper():15} : {total_records:,}")


# =========================================
# 5. CONNECT TO MYSQL
# =========================================

password = getpass("\nEnter MySQL root password: ")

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
    # 6. RECORD COUNT VALIDATION
    # =========================================

    print("\n" + "=" * 75)
    print("1. RECORD COUNT VALIDATION")
    print("=" * 75)

    total_csv_records = 0
    total_mysql_records = 0

    count_status = True

    for table_name in TABLES:

        cursor.execute(
            f"SELECT COUNT(*) FROM `{table_name}`"
        )

        mysql_count = cursor.fetchone()[0]

        csv_count = csv_counts[table_name]

        total_csv_records += csv_count
        total_mysql_records += mysql_count

        status = (
            "PASS"
            if csv_count == mysql_count
            else "FAIL"
        )

        if status == "FAIL":
            count_status = False

        print(
            f"{table_name.upper():15} | "
            f"CSV: {csv_count:>7,} | "
            f"MySQL: {mysql_count:>7,} | "
            f"{status}"
        )

    print("-" * 75)

    print("Total CSV Records  :", f"{total_csv_records:,}")
    print("Total MySQL Records:", f"{total_mysql_records:,}")

    print(
        "\nRECORD COUNT STATUS:",
        "PASS" if count_status else "FAIL"
    )


    # =========================================
    # 7. NULL VALUE VALIDATION
    # =========================================

    print("\n" + "=" * 75)
    print("2. NULL VALUE VALIDATION")
    print("=" * 75)

    total_null_values = 0

    for table_name in TABLES:

        cursor.execute(
            f"SHOW COLUMNS FROM `{table_name}`"
        )

        columns = cursor.fetchall()

        table_null_count = 0

        for column in columns:

            column_name = column[0]

            query = (
                f"SELECT COUNT(*) FROM `{table_name}` "
                f"WHERE `{column_name}` IS NULL"
            )

            cursor.execute(query)

            null_count = cursor.fetchone()[0]

            table_null_count += null_count

        total_null_values += table_null_count

        status = (
            "PASS"
            if table_null_count == 0
            else "FAIL"
        )

        print(
            f"{table_name.upper():15} | "
            f"NULL Values: {table_null_count:>5} | "
            f"{status}"
        )

    print("-" * 75)

    print("Total NULL Values:", total_null_values)


    # =========================================
    # 8. PRIMARY KEY VALIDATION
    # =========================================

    print("\n" + "=" * 75)
    print("3. PRIMARY KEY VALIDATION")
    print("=" * 75)

    pk_status = True

    for table_name, details in TABLES.items():

        primary_key = details["primary_key"]

        query = f"""
            SELECT COUNT(*)
            FROM (
                SELECT `{primary_key}`
                FROM `{table_name}`
                GROUP BY `{primary_key}`
                HAVING COUNT(*) > 1
            ) AS duplicate_records
        """

        cursor.execute(query)

        duplicate_count = cursor.fetchone()[0]

        null_query = f"""
            SELECT COUNT(*)
            FROM `{table_name}`
            WHERE `{primary_key}` IS NULL
        """

        cursor.execute(null_query)

        null_count = cursor.fetchone()[0]

        status = (
            "PASS"
            if duplicate_count == 0 and null_count == 0
            else "FAIL"
        )

        if status == "FAIL":
            pk_status = False

        print(
            f"{table_name.upper():15} | "
            f"Duplicates: {duplicate_count:>3} | "
            f"NULL: {null_count:>3} | "
            f"{status}"
        )


    # =========================================
    # 9. FOREIGN KEY VALIDATION
    # =========================================

    print("\n" + "=" * 75)
    print("4. FOREIGN KEY VALIDATION")
    print("=" * 75)

    fk_status = True

    for (
        child_table,
        child_column,
        parent_table,
        parent_column
    ) in FOREIGN_KEYS:

        query = f"""
            SELECT COUNT(*)
            FROM `{child_table}` AS child
            LEFT JOIN `{parent_table}` AS parent
                ON child.`{child_column}` = parent.`{parent_column}`
            WHERE child.`{child_column}` IS NOT NULL
              AND parent.`{parent_column}` IS NULL
        """

        cursor.execute(query)

        invalid_count = cursor.fetchone()[0]

        status = (
            "PASS"
            if invalid_count == 0
            else "FAIL"
        )

        if status == "FAIL":
            fk_status = False

        print(
            f"{child_table}.{child_column} "
            f"-> {parent_table}.{parent_column}"
        )

        print(
            f"Invalid References: {invalid_count} | {status}\n"
        )


    # =========================================
    # 10. FINAL VALIDATION SUMMARY
    # =========================================

    print("\n" + "=" * 75)
    print("FINAL MYSQL VALIDATION SUMMARY")
    print("=" * 75)

    print(
        "Record Count Validation:",
        "PASS" if count_status else "FAIL"
    )

    print(
        "NULL Value Validation:",
        "PASS" if total_null_values == 0 else "FAIL"
    )

    print(
        "Primary Key Validation:",
        "PASS" if pk_status else "FAIL"
    )

    print(
        "Foreign Key Validation:",
        "PASS" if fk_status else "FAIL"
    )

    all_valid = (
        count_status
        and total_null_values == 0
        and pk_status
        and fk_status
    )

    print("\n" + "=" * 75)

    if all_valid:
        print("FINAL STATUS: ALL MYSQL VALIDATIONS PASSED!")
    else:
        print("FINAL STATUS: SOME VALIDATIONS FAILED!")

    print("=" * 75)


except Exception as error:

    print("\nERROR:", error)


finally:

    if cursor:
        cursor.close()

    if connection and connection.is_connected():
        connection.close()

        print("\nMySQL Connection Closed.")
