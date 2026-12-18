
from db_connection import get_connection

connection = get_connection()

if connection:
    print("SUCCESS: MySQL connected!")

    cursor = connection.cursor()
    cursor.execute("SELECT DATABASE()")

    print("Database:", cursor.fetchone()[0])

    cursor.close()
    connection.close()

    print("Connection closed successfully.")

else:
    print("FAILED: Check your MySQL configuration.")
