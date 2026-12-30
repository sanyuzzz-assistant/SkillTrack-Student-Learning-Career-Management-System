import mysql.connector


def get_db_connection():
    connection = mysql.connector.connect(
        host="localhost",
        user="root",
        password="guddi",
        database="skilltrack_db"
    )

    return connection

if __name__ == "__main__":
    try:
        connection = get_db_connection()

        if connection.is_connected():
            print("MySQL database connected successfully!")

            connection.close()

    except mysql.connector.Error as error:
        print("database connection failed:", error)        