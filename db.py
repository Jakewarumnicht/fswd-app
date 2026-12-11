import sqlite3
#User (Login)

#Student profile (Profil der Studierenden)

#company (Automatisch importierte Unternehmensdaten)

#Jobposting (Automatisch von der Website geholte Werkstudentenstellen)

#Tag (Schlagwörter)

#Bookmark (Merkliste für interessante Stellen)
def get_connection():
  return sqlite3.connect("uni2work.db")

def create_bookmark_table():
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS Bookmark (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER NOT NULL,
    job_id INTEGER NOT NULL,
    status TEXT DEFAULT 'gemerkt',
    note TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    """)

    connection.commit()
    connection.close()

def add_bookmark(user_id, job_id):
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute(
      "INSERT INTO Bookmark (user_id, job_id) VALUES (?, ?)",
      (user_id, job_id)
    )

    connection.commit()
    connection.close()

def get_bookmarks(user_id):
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute(
      "SELECT * FROM Bookmark WHERE user_id = ?",
      (user_id,)
    )

    bookmarks = cursor.fetchall()
    connection.close()

    return bookmarks

def delete_bookmark(bookmark_id):
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute(
        "DELETE FROM Bookmark WHERE id = ?",
        (bookmark_id,)
    )

    connection.commit()
    connection.close()

def update_bookmark_status(bookmark_id, status):
  connection = get_connection()
  cursor = connection.cursor()

  cursor.execute(
    "UPDATE Bookmark SET status = ? WHERE id = ?",
    (status, bookmark_id)
  )

  connection.commit()
  connection.close()
  connection.commit()
  connection.close()

def update_bookmark_note(bookmark_id, note):
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute(
      "UPDATE Bookmark SET note = ? WHERE id = ?",
      (note, bookmark_id)
    )

  connection.commit()
  connection.close()
