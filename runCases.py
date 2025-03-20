import sqlite3
import os

conn = sqlite3.connect('flydb.sqlite')
c = conn.cursor()

brukstilfeller = ['brukstilfelle1', 'brukstilfelle2', 'brukstilfelle3',
                  'brukstilfelle4', 'brukstilfelle7']

for folder in brukstilfeller:
    sql_file_path = os.path.join(folder, f'{folder}.sql')
    if os.path.exists(sql_file_path):
        with open(sql_file_path, 'r') as file:
            sql_script = file.read()
        c.executescript(sql_script)

conn.commit()
conn.close()
