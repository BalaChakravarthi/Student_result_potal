import mysql.connector

def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="4447",  # your MySQL password
        database="resultdb"
    )
