from flask import Flask, render_template, request, jsonify
from models import db, Note

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///database.db"

db.init_app(app)

with app.app_context():
    db.create_all()
with app.app_context():
    db.create_all()
@app.route("/")
def home():
    return render_template("index.html")

@app.route("/notes", methods=["GET"])
def get_notes():
    notes = Note.query.all()
    return jsonify([
        {"id": n.id, "title": n.title}
        for n in notes
    ])

@app.route("/notes", methods=["POST"])
def add_note():
    data = request.json

    note = Note(title=data["title"])

    db.session.add(note)
    db.session.commit()

    return jsonify({"message": "Added"})

@app.route("/notes/<int:id>", methods=["DELETE"])
def delete_note(id):
    note = Note.query.get(id)

    if note:
        db.session.delete(note)
        db.session.commit()

    return jsonify({"message": "Deleted"})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)