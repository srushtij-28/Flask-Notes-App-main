from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)

# ---------- Database Setup ----------
conn = sqlite3.connect("notes.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS notes (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    content TEXT
)
""")

conn.commit()
conn.close()

# ---------- Home ----------
@app.route("/")
def index():
    conn = sqlite3.connect("notes.db")
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM notes")
    notes = cursor.fetchall()

    conn.close()

    return render_template("index.html", notes=notes)

# ---------- Add Note ----------
@app.route("/add", methods=["POST"])
def add_note():
    content = request.form["content"]

    conn = sqlite3.connect("notes.db")
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO notes (content) VALUES (?)",
        (content,)
    )

    conn.commit()
    conn.close()

    return redirect("/")

# ---------- Delete Note ----------
@app.route("/delete/<int:note_id>")
def delete_note(note_id):
    conn = sqlite3.connect("notes.db")
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM notes WHERE id=?",
        (note_id,)
    )

    conn.commit()
    conn.close()

    return redirect("/")

# ---------- Run ----------
if __name__ == "__main__":
    app.run(debug=True)
