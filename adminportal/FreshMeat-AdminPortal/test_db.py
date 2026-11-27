from database import get_db_connection

try:
    connection = get_db_connection()

    result = connection.execute(
        "SELECT DATABASE() AS db_name"
    ).fetchone()

    print("Admin database connected successfully!")
    print("Connected database:", result["db_name"])

    connection.close()

except Exception as error:
    print("Admin database connection failed!")
    print("Error:", error)