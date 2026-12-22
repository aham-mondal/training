import psycopg2
from config import DB_CONFIG

connection = psycopg2.connect(**DB_CONFIG)
cur = connection.cursor()

name = input("Enter student name: ") # Pass: (' OR '1'='1' --) as the name to see the effect of the SQL Injection

query = f"""
    SELECT *
    FROM python_students
    WHERE name = '{name}';
"""
cur.execute(query)
rows = cur.fetchall()
for row in rows:
    print(row)

cur.close()
connection.close()