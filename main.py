import mysql.connector
from mysql.connector import Error

def create_connection():
    
    try:
        connection = mysql.connector.connect(
            host='localhost',
            user='root',
            password='',
            database='resume_builder'
        )
        if connection.is_connected():
            db_info = connection.get_server_info()
            print(f"Connected {db_info}")
        return connection
       except Error as e:
         print(f"Error while connecting to mysql: {e}")
         return None
def create_table(connection):
    try:
       cursor = connection.cursor()
       create_table_query = """
       CREATE TABLE IF NOT EXISTS (
       id INT AUTO_INCEREMENT PRIMARY KEY,
       name VARCHAR(255),
       age INT,
       address VARCHAR(255)
       )
       """
       
        