from flask import Flask, request, jsonify

app = Flask(__name__)

notes = []  # in-memory list to store notes

@app.route("/hello", methods=["GET"])
def hello():
    return jsonify({"message": "Hello Aalok, welcome to Day 3!"})

@app.route("/note", methods=["POST"])
def add_note():
    data = request.get_json()
    note = data.get("note")
    notes.append(note)  # store the note
    return jsonify({"status": "success", "note_received": note})

@app.route("/notes", methods=["GET"])
def get_notes():
    return jsonify({"all_notes": notes})

@app.route("/note/<int:index>", methods=["DELETE"])
def delete_note(index):
    if 0 <= index < len(notes):
        removed = notes.pop(index)
        return jsonify({"status": "deleted", "note": removed})
    else:
        return jsonify({"status": "error", "message": "Invalid index"}), 404

@app.route("/note/<int:index>", methods=["PUT"])
def update_note(index):
    if 0 <= index < len(notes):
        data = request.get_json()
        notes[index] = data.get("note", notes[index])
        return jsonify({"status": "updated", "note": notes[index]})
    else:
        return jsonify({"status": "error", "message": "Invalid index"}), 404


if __name__ == "__main__":
    app.run(debug=True)
