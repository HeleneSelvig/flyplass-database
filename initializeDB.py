import sqlite3

conn = sqlite3.connect('flydb.sqlite')
c = conn.cursor()
with open('createDB.sql', 'r') as file:
    sql_script = file.read()
c.executescript(sql_script)
conn.commit()
conn.close()
