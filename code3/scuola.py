import sqlite3

conn = sqlite3.connect('scuola.sqlite')
cur = conn.cursor()

cur.execute('DROP TABLE IF EXISTS Student')
cur.execute('DROP TABLE IF EXISTS Class')
cur.execute('''CREATE TABLE Class (
    id INTEGER PRIMARY KEY,
    name TEXT UNIQUE)''')
cur.execute('''CREATE TABLE Student (
    id INTEGER PRIMARY KEY,
    name TEXT,
    class_id INTEGER)''')

cur.execute("INSERT INTO Class (name) VALUES ('3A')")
cur.execute("SELECT id FROM Class WHERE name = '3A'")
class_id = cur.fetchone()[0]

cur.execute('INSERT INTO Student (name, class_id) VALUES (?, ?)',
            ('Gaia', class_id))
cur.execute('INSERT INTO Student (name, class_id) VALUES (?, ?)',
            ('Marco', class_id))
conn.commit()

cur.execute('''SELECT Student.name, Class.name
    FROM Student JOIN Class ON Student.class_id = Class.id''')
for row in cur:
    print(row)

conn.close()
