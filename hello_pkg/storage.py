import sqlite3


def save_and_load(text):
    connection = sqlite3.connect(":memory:")
    cursor = connection.cursor()
    cursor.execute(
        "CREATE TABLE messages (id INTEGER PRIMARY KEY, body TEXT, "
        "length INTEGER)"
    )
    cursor.execute(
        "INSERT INTO messages (body, length) VALUES (?, ?)",
        (text, len(text)),
    )
    connection.commit()
    cursor.execute(
        "SELECT body FROM messages WHERE length = ? ORDER BY id DESC",
        (len(text),),
    )
    row = cursor.fetchone()
    connection.close()
    return row[0]
