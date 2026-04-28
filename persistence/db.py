import mysql.connector

def get_coonection():
    return mysql.connector.connect(
        host="localhost",
        port=3308,
        user="root",
        password="guzman",
        database="cheemsdb"
    )
