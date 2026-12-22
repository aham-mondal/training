import psycopg2
from config import DB_CONFIG

# Establish Connection
# connection = psycopg2.connect(
#     host="localhost",
#     port=5432,
#     database="myDB",
#     user="postgres",
#     password="XXXXX"
# )

# Create Cursor
# cur = connection.cursor()

# Execute query
# cur.execute("select version();")
# Fetch the result of the query
# res = cur.fetchone()
# print(res)

# query = """create table python_students (
#     student_id SERIAL PRIMARY KEY,
#     name VARCHAR(100) NOT NULL,
#     age INTEGER,
#     course VARCHAR(100));"""

# cur.execute(query)
# print("Table added successfully")
# connection.commit()

# query = """SELECT table_name
# FROM information_schema.tables
# WHERE table_schema = 'public';"""

# cur.execute(query)
# res = cur.fetchall()
# print(res)

# query = """insert into python_students
#     values  (1, 'Spongebob', 20, 'Python'),
#             (2, 'Alice', 43, 'Python'),
#             (3, 'Squidward', 60, 'Python'),
#             (4, 'Squarepants', 35, 'Python');"""
# cur.execute(query)
# connection.commit()

# cur.execute("select * from python_students;")
# print(cur.fetchall())

# query = """INSERT INTO python_students (name, age, course)
# VALUES ('Patrick', 25, 'Python');"""
# cur.execute(query)
# connection.commit()

# cur.execute("select * from python_students;")
# print(cur.fetchall())

# name = input("Enter the name: ")
# age = int(input("Enter the age: "))
# course = input("Enter course: ")
# query = """insert into python_students (name, age, course)
#             values (%s, %s, %s);"""
# values = (name, age, course)
# cur.execute(query, values)
# connection.commit()
# cur.execute("Select * from python_students;")
# rows = cur.fetchall()
# for row in rows:
#     print(row)

# id = int(input("Enter the student_id: "))
# course = input("Enter course: ")
# query = """update python_students
#             set course = %s
#             where student_id = %s;"""
# values = (course, id)
# cur.execute(query, values)
# print(f"{cur.rowcount} rows affected.")
# connection.commit()
# cur.execute("Select * from python_students;")
# rows = cur.fetchall()
# for row in rows:
#     print(row)

# id = int(input("Enter the student_id: "))
# query = """delete from python_students
#             where student_id = %s;"""
# values = (id,)
# cur.execute(query, values)
# print(f"{cur.rowcount} rows affected.")
# connection.commit()
# cur.execute("Select * from python_students;")
# rows = cur.fetchall()
# for row in rows:
#     print(row)

# cur.close()
# connection.close()

# connection = None
# cur = None
# try:
#     connection = psycopg2.connect(
#         host="localhost",
#         port=5432,
#         database="myDB",
#         user="postgres",
#         password="XXXXXX"
#     )
#     cur = connection.cursor()
#     print("Successfully connected to PostgreSQL!")

# except Exception as e:
#     print("Error", e)

# finally:
#     if cur is not None:
#         cur.close()
#     if connection is not None:
#         connection.close()


connection = None
cur = None
try:
    connection = psycopg2.connect(**DB_CONFIG)
    cur = connection.cursor()
    print("Successfully connected to PostgreSQL!")
    query = """
        INSERT INTO python_students
        (student_id, name, age, course)
        VALUES (1, 'John', 25, 'Python');
    """
    cur.execute(query)
    connection.commit()
except psycopg2.Error as e:
    print("Database Error: ", e)
    if connection is not None:
        connection.rollback()
    print("Transaction rolled back")
    if cur is not None:
        cur.execute("SELECT * FROM python_students;")
        rows = cur.fetchall()
        for row in rows:
            print(row)
finally:
    if cur is not None:
        cur.close()
    if connection is not None:
        connection.close()