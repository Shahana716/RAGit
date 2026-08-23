from app.database import get_connection


print("Connecting to PostgreSQL...")

connection = get_connection()

print("Connected successfully!")

connection.close()

print("Connection closed.")