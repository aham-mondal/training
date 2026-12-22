import psycopg2
from config import DB_CONFIG

connection = psycopg2.connect(**DB_CONFIG)
# print("Autocommit:", connection.autocommit)

cur = connection.cursor()

# cur.execute("""
#     INSERT INTO python_students (name, age, course)
#     VALUES (%s, %s, %s);
# """, ("Test Student", 22, "PostgreSQL"))
# print("Record inserted.")
# print("Rows affected:", cur.rowcount)
# # Check the transaction status before committing
# print("Transaction status:", connection.get_transaction_status())
# connection.commit()
# print("Transaction committed.")


connection.autocommit = True

print("Autocommit:", connection.autocommit)

cur = connection.cursor()

cur.execute("""
    INSERT INTO python_students (name, age, course)
    VALUES (%s, %s, %s);
""", ("Autocommit Student", 23, "PostgreSQL"))

print("Record inserted automatically.")
print("Rows affected:", cur.rowcount)


cur.close()
connection.close()
