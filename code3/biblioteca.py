import sqlite3

conn = sqlite3.connect('biblioteca.sqlite')
cur = conn.cursor()

cur.execute('DROP TABLE IF EXISTS Book')
cur.execute('CREATE TABLE Book (title TEXT, year INTEGER)')

cur.execute('INSERT INTO Book (title, year) VALUES (?, ?)',
            ('Il nome della rosa', 1980))
cur.execute('INSERT INTO Book (title, year) VALUES (?, ?)',
            ('Se questo è un uomo', 1947))
conn.commit()

cur.execute('SELECT title, year FROM Book ORDER BY year')
for row in cur:
    print(row)

cur.execute('DELETE FROM Book')
conn.commit()
conn.close()
