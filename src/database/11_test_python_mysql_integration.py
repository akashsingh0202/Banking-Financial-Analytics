
import mysql.connector

from getpass import getpass


# =========================================
# 1. DATABASE CONFIGURATION
# =========================================

DATABASE_NAME = "banking_financial_analytics"

EXPECTED_COUNTS = {
    "branches": 35,
    "customers": 12000,
    "accounts": 15781,
    "transactions": 100000,
    "loans": 4500,
    "cards": 8000
}


# =========================================
# 2. CONNECT TO MYSQL
# =========================================

password = getpass("Enter MySQL root password: ")

connection = None
cursor = None

all_checks_passed = True

try:

    connection = mysql.connector.connect(
        host="localhost",
        port=3306,
        user="root",
        password=password,
        database=DATABASE_NAME
    )

    cursor = connection.cursor()

    print("=" * 75)
    print("PYTHON - MYSQL INTEGRATION TESTING")
    print("=" * 75)

    print("\nSuccessfully Connected to MySQL!")


    # =========================================
    # 3. DATABASE CONNECTION TEST
    # =========================================

    cursor.execute("""
        SELECT DATABASE(), VERSION()
    """)

    database_info = cursor.fetchone()

    print("\nDATABASE CONNECTION TEST")
    print("Database:", database_info[0])
    print("MySQL Version:", database_info[1])

    if database_info[0] == DATABASE_NAME:
        print("STATUS: PASS")
    else:
        print("STATUS: FAIL")
        all_checks_passed = False


    # =========================================
    # 4. TABLE EXISTENCE TEST
    # =========================================

    cursor.execute("""
        SELECT TABLE_NAME
        FROM information_schema.TABLES
        WHERE TABLE_SCHEMA = %s
          AND TABLE_TYPE = 'BASE TABLE'
    """, (DATABASE_NAME,))

    existing_tables = {
        row[0].lower()
        for row in cursor.fetchall()
    }

    expected_tables = set(EXPECTED_COUNTS.keys())

    missing_tables = expected_tables - existing_tables

    print("\nTABLE EXISTENCE TEST")

    for table_name in EXPECTED_COUNTS:

        if table_name in existing_tables:
            print(f"{table_name.upper():15} : PASS")
        else:
            print(f"{table_name.upper():15} : FAIL")
            all_checks_passed = False


    # =========================================
    # 5. RECORD COUNT TEST
    # =========================================

    print("\nRECORD COUNT TEST")

    for table_name, expected_count in EXPECTED_COUNTS.items():

        if table_name not in existing_tables:
            continue

        cursor.execute(
            f"SELECT COUNT(*) FROM `{table_name}`"
        )

        actual_count = cursor.fetchone()[0]

        status = (
            "PASS"
            if actual_count == expected_count
            else "FAIL"
        )

        if status == "FAIL":
            all_checks_passed = False

        print(
            f"{table_name.upper():15} | "
            f"Expected: {expected_count:>7,} | "
            f"Actual: {actual_count:>7,} | "
            f"{status}"
        )


    # =========================================
    # 6. MULTI-TABLE JOIN TEST
    # =========================================

    print("\nMULTI-TABLE JOIN TEST")

    join_query = """
        SELECT COUNT(*)
        FROM transactions AS t

        INNER JOIN accounts AS a
            ON t.AccountID = a.AccountID

        INNER JOIN customers AS c
            ON a.CustomerID = c.CustomerID

        INNER JOIN branches AS b
            ON a.BranchID = b.BranchID
    """

    cursor.execute(join_query)

    joined_records = cursor.fetchone()[0]

    print(
        "Transactions successfully connected "
        "with Accounts, Customers and Branches:",
        f"{joined_records:,}"
    )

    if joined_records == EXPECTED_COUNTS["transactions"]:
        print("JOIN TEST STATUS: PASS")
    else:
        print("JOIN TEST STATUS: FAIL")
        all_checks_passed = False


    # =========================================
    # 7. DISPLAY JOINED SAMPLE RECORDS
    # =========================================

    print("\nJOINED SAMPLE RECORDS\n")

    sample_query = """
        SELECT
            t.TransactionID,
            c.CustomerName,
            a.AccountType,
            b.BranchName,
            t.TransactionType,
            t.Amount

        FROM transactions AS t

        INNER JOIN accounts AS a
            ON t.AccountID = a.AccountID

        INNER JOIN customers AS c
            ON a.CustomerID = c.CustomerID

        INNER JOIN branches AS b
            ON a.BranchID = b.BranchID

        ORDER BY t.TransactionID

        LIMIT 5
    """

    cursor.execute(sample_query)

    sample_records = cursor.fetchall()

    for record in sample_records:
        print(record)


    # =========================================
    # 8. FINAL INTEGRATION TEST SUMMARY
    # =========================================

    print("\n" + "=" * 75)
    print("FINAL INTEGRATION TEST SUMMARY")
    print("=" * 75)

    if all_checks_passed:
        print("DATABASE CONNECTION: PASS")
        print("TABLE EXISTENCE: PASS")
        print("RECORD COUNT: PASS")
        print("MULTI-TABLE JOIN: PASS")

        print("\nFINAL STATUS: PYTHON-MYSQL INTEGRATION SUCCESSFUL!")

    else:
        print("FINAL STATUS: SOME INTEGRATION TESTS FAILED!")


except Exception as error:

    print("\nINTEGRATION TEST ERROR:", error)


finally:

    if cursor:
        cursor.close()

    if connection and connection.is_connected():
        connection.close()

        print("\nMySQL Connection Closed.")
