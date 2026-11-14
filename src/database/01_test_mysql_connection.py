
import mysql.connector
from mysql.connector import Error
from getpass import getpass

# MySQL connection details
host = "localhost"
port = 3306
user = "root"

# Securely ask for MySQL password
password = getpass("Enter MySQL root password: ")

connection = None

try:
    # Establish connection with MySQL Server
    connection = mysql.connector.connect(
        host=host,
        port=port,
        user=user,
        password=password,
        connection_timeout=10
    )

    if connection.is_connected():
        print("\nSuccessfully Connected to MySQL!")

        # Create cursor to execute SQL queries
        cursor = connection.cursor()

        # Check MySQL Server version
        cursor.execute("SELECT VERSION()")

        version = cursor.fetchone()

        print("MySQL Server Version:", version[0])

        cursor.close()

except Error as e:
    print("\nMySQL Connection Failed!")
    print("Error:", e)

finally:
    if connection is not None and connection.is_connected():
        connection.close()
        print("\nMySQL Connection Closed.")
