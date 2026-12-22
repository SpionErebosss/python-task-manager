import sqlite3

def Createdb():
    data = sqlite3.connect("save.db")
    return data


def createTable():
    data = Createdb()
    cursor = data.cursor()
    cursor.execute("CREATE TABLE IF NOT EXISTS users (Title TEXT, Aufgabe TEXT, priority TEXT, Finished TEXT, id INTEGER PRIMARY KEY)")
    data.commit()
    data.close()


def save(Title, Aufgabe, priority, Finished):
    data = Createdb()
    cursor = data.cursor()
    cursor.execute("INSERT INTO users (Title, Aufgabe, priority, Finished)  VALUES (?, ?, ?, ?)", (Title, Aufgabe, priority, Finished))
    itemId = cursor.lastrowid
    data.commit()
    data.close()
    return itemId

def load():
    data = Createdb()
    cursor = data.cursor()
    cursor.execute("SELECT * FROM users")
    outp = cursor.fetchall()
    data.close()
    return outp

def deletion(id):
    data = Createdb()
    cursor = data.cursor()
    cursor.execute("DELETE FROM users WHERE id = ?", (id,))
    data.commit()
    data.close()


def UpdateWorkProgress(progress, id):
    data = Createdb()
    cursor = data.cursor()
    cursor.execute("UPDATE users SET Finished = ? WHERE id = ?", (progress, id))
    data.commit()
    data.close()


def ShowOnlyOpenJobsDEF():
    data = Createdb()
    cursor = data.cursor()
    cursor.execute("SELECT * FROM users WHERE Finished = ?", ("InArbeit",))
    ergebniss = cursor.fetchall()
    data.close()
    return ergebniss