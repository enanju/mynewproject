from flask import Flask, jsonify, redirect, render_template, request, url_for
from crud_app import (
    create_note,
    create_task,
    delete_note,
    delete_task,
    init_db,
    read_notes,
    read_tasks,
    update_note,
    update_task,
)

app = Flask(__name__)
init_db()


# --- TASKS ---
@app.route("/", methods=["GET"])
def index():
    tasks = read_tasks()
    return render_template("index.html", tasks=tasks)


@app.route("/add", methods=["POST"])
def add_task():
    title = request.form.get("title", "").strip()
    status = request.form.get("status", "pending").strip() or "pending"
    if title:
        create_task(title, status)
    return redirect(url_for("index"))


@app.route("/update/<int:task_id>", methods=["POST"])
def edit_task(task_id: int):
    title = request.form.get("title", "").strip()
    status = request.form.get("status", "pending").strip() or "pending"
    if title:
        update_task(task_id, title, status)
    return redirect(url_for("index"))


@app.route("/delete/<int:task_id>", methods=["POST"])
def remove_task(task_id: int):
    delete_task(task_id)
    return redirect(url_for("index"))


# --- NOTES ---
@app.route("/notes", methods=["GET"])
def notes_page():
    notes = read_notes()
    return render_template("notes.html", notes=notes)


@app.route("/notes/add", methods=["POST"])
def add_note():
    subject = request.form.get("subject", "").strip()
    body = request.form.get("body", "").strip()
    if subject and body:
        create_note(subject, body)
    return redirect(url_for("notes_page"))


@app.route("/notes/update/<int:note_id>", methods=["POST"])
def edit_note(note_id: int):
    subject = request.form.get("subject", "").strip()
    body = request.form.get("body", "").strip()
    if subject and body:
        update_note(note_id, subject, body)
    return redirect(url_for("notes_page"))


@app.route("/notes/delete/<int:note_id>", methods=["POST"])
def remove_note(note_id: int):
    delete_note(note_id)
    return redirect(url_for("notes_page"))


if __name__ == "__main__":
    app.run(debug=True)