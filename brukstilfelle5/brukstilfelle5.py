import sqlite3
import os

def run_sql_script_and_print_results(db_path, sql_file_path):
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    if os.path.exists(sql_file_path):
        with open(sql_file_path, 'r') as file:
            sql_script = file.read()
        cursor.executescript(sql_script)
        conn.commit()

        cursor.execute(sql_script)
        rows = cursor.fetchall()
        for row in rows:
            print(row)

    conn.close()

db_path = 'flydb.sqlite'
sql_file_path = os.path.join('brukstilfelle5', 'brukstilfelle5.sql')

run_sql_script_and_print_results(db_path, sql_file_path)