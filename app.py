
from flask import Flask, request, jsonify, render_template
import sqlite3

app = Flask(__name__)

def connect():
    return sqlite3.connect("tasks.db")

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/api/tasks", methods=["GET", "POST"])
def tasks():
    con = connect()

    if request.method == "POST":
        task = request.json["task"]
        con.execute("INSERT INTO tasks (task) VALUES (?)", (task,))
        con.commit()
        con.close()
        return jsonify({"message": "Task added"})

    rows = con.execute("SELECT * FROM tasks").fetchall()
    con.close()
    return jsonify([{"id": r[0], "task": r[1]} for r in rows])

@app.route("/api/tasks/<int:id>", methods=["DELETE"])
def delete_task(id):
    con = connect()
    con.execute("DELETE FROM tasks WHERE id=?", (id,))
    con.commit()
    con.close()
    return jsonify({"message": "Task deleted"})

if __name__ == "__main__":
    con = connect()
    con.execute("""CREATE TABLE IF NOT EXISTS tasks (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        task TEXT NOT NULL
    )""")
    con.commit()
    con.close()
    app.run(debug=True)
  
