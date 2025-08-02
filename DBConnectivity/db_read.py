import sqlite3

conn = sqlite3.connect('mydata.db')
cursor = conn.cursor()

cursor.execute("SELECT * FROM users")
rows = cursor.fetchall()

for row in rows:
    print("ID:", row[0], "Name:", row[1], "Age:", row[2])

conn.close()
