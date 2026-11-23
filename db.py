import sqlite3

# 1. Mit Datenbank verbinden
db_con = sqlite3.connect("instance/todos.sqlite")

# 2. sql statment 
sql = CREATE TABLE todo (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    complete BOOLEAN DEFAULT FALSE,
    description TEXT NOT NULL
);

# 3. execute
db_con.execute(sql)
