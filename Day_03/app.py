# run this in terminal : pip install flask

from flask import Flask, request, jsonify

# Create the Flask app
app = Flask(__name__)

# Simple GET route
@app.route("/hello", methods=["GET"])
def hello():
    return jsonify({"message": "Hello Aalok, welcome to Day 3!"})

# Simple POST route
@app.route("/note", methods=["POST"])
def add_note():
    data = request.get_json()  # get JSON sent by client
    note = data.get("note")    # extract "note" field
    return jsonify({"status": "success", "note_received": note})

if __name__ == "__main__":
    app.run(debug=True)
