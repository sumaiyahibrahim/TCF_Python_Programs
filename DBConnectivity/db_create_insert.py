import sqlite3

conn = sqlite3.connect('mydata.db')
cursor = conn.cursor()

cursor.execute('''
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY,
        name TEXT,
        age INTEGER
    )
''')

cursor.execute("INSERT INTO users (name, age) VALUES (?, ?)", ("Ravi", 22))

conn.commit()
conn.close()

print("User inserted successfully.")
