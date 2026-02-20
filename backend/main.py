from flask import Flask, request, jsonify

app = Flask(__name__)

notes = []

@app.route("/")
def home():
    return jsonify({"message": "Flask Notes API Running 🚀"})

@app.route("/notes", methods=["GET"])
def get_notes():
    return notes

@app.route("/notes", methods=["POST"])
def add_note():
    data = request.json
    note = {
        "title": data.get("title"),
        "content": data.get("content")
    }
    notes.append(note)
    return jsonify({"message": "Note added successfully"})

if __name__ == "__main__":
    app.run(debug=True)