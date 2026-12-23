from sqlalchemy import create_engine, URL, text, MetaData
from sqlalchemy import Table, Column, Integer, String

DATABASE_URL = URL.create(
    drivername="postgresql+psycopg2",
    username="postgres",
    password="Aham@2004",
    host="localhost",
    port=5432,
    database="myDB"
)
engine = create_engine(DATABASE_URL)
# print(engine.url)

metadata = MetaData()
students = Table(
    "python_students",
    metadata,
    # Column("student_id", Integer, primary_key=True),
    # Column("name", String(100)),
    # Column("age", Integer),
    # Column("course", String(100))
    autoload_with=engine
)

# connection = engine.connect()

with engine.connect() as connection:
    # print("Successfully connected to PostgresSQL!")
    # result = connection.execute(text("select version()"))
    # print(result.fetchone())

    # result = connection.execute(text("select * from python_students"))
    # rows = result.fetchall()
    # for row in rows:
    #     print(row)

    # connection.execute(
    #     text("insert into python_students (name, age, course) values (:name, :age, :course)"),
    #     {"name": "Rahul", "age": 31, "course": "Python"}
    # )
    # connection.commit()

    # result = connection.execute(text("select * from python_students"))
    # rows = result.fetchall()
    # for row in rows:
    #     print(row)

    # row = None
    # sid = int(input("Enter the student id"))
    # query = """select * from python_students where student_id = :id"""
    # result = connection.execute(
    #     text(query),
    #     {"id": sid}
    # )
    # row = result.fetchone()
    # if row is None:
    #     print("Student not found.")
    # else:
    #     print(row)

    # sid = int(input("Enter the SID: "))
    # course = input("Enter the course: ")
    # query = """update python_students
    #             set course = :course
    #             where student_id = :id"""
    # result = connection.execute(
    #     text(query),
    #     {"course": course,
    #      "id": sid}
    # )
    # connection.commit()
    # print(f"{result.rowcount} rows affected.")
    # result = connection.execute(text("select * from python_students"))
    # rows = result.fetchall()
    # for row in rows:
    #     print(row)

    # sid = int(input("Enter the SID: "))
    # query = """delete from python_students
    #             where student_id = :id"""
    # result = connection.execute(
    #     text(query),
    #     {"id": sid}
    # )
    # connection.commit()
    # print(f"{result.rowcount} rows affected.")
    # result = connection.execute(text("select * from python_students"))
    # rows = result.fetchall()
    # for row in rows:
    #     print(row)



    pass


connection.close()