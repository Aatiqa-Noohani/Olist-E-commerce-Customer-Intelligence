
from db_connection import get_connection


connection = get_connection()

if connection:

    cursor = connection.cursor()

    try:
        cursor.execute("SHOW TABLES")
        tables = cursor.fetchall()

        print("\nDATABASE TABLE VALIDATION")
        print("-" * 45)

        for table in tables:

            table_name = table[0]

            query = f"SELECT COUNT(*) FROM `{table_name}`"

            cursor.execute(query)

            row_count = cursor.fetchone()[0]

            print(f"{table_name:<25} {row_count:>10,} rows")

        print("-" * 45)
        print("Validation completed.")

    finally:
        cursor.close()
        connection.close()

else:
    print("Database connection failed.")

