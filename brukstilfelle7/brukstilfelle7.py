import sqlite3
import os


def get_table_data(cursor, table_name):
    cursor.execute(f"SELECT * FROM {table_name};")
    return cursor.fetchall()


def run_sql_script_and_print_inserts(db_path, sql_file_path):
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
    tables = cursor.fetchall()
    initial_data = {table[0]: get_table_data(
        cursor, table[0]) for table in tables}

    if os.path.exists(sql_file_path):
        with open(sql_file_path, 'r') as file:
            sql_script = file.read()
        cursor.executescript(sql_script)
        conn.commit()

        cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
        tables = cursor.fetchall()
        for table in tables:
            table_name = table[0]
            new_data = get_table_data(cursor, table_name)
            if new_data != initial_data.get(table_name):
                print(f"Table: {table_name}")
                for row in new_data:
                    print(row)
                print("\n")

    conn.close()


db_path = 'flydb.sqlite'
sql_file_path = os.path.join('brukstilfelle7', 'brukstilfelle7.sql')

run_sql_script_and_print_inserts(db_path, sql_file_path)
