from flask import Flask, request, jsonify
import uuid

app = Flask(__name__)
notes = {}
ids = 0

@app.route("/", methods=["GET"])
def index():
    return "", 200

@app.route("/echo", methods=["GET"])
def echo():
    msg = request.args.get("msg", "")
    
    return jsonify({"msg": msg}), 200

@app.route("/notes", methods=["POST"])
def notes_post():
    data = request.get_json()

    if data is None:
        return "", 400
    
    text = data.get("text")
    if isinstance(text, str):
        global ids
        notes[ids] = text
        ids += 1

        return jsonify({"id": ids-1}), 201

    return "", 400

@app.route("/notes/<int:note_id>", methods=["GET"])
def notes_get(note_id):
    text = notes.get(note_id)
    print(notes, text)

    if text is None:
        return "", 404

    return jsonify({"id": note_id, "text": text}), 200

@app.route("/notes/<int:note_id>", methods=["DELETE"])
def notes_delete(note_id):
    if notes.get(note_id) is None:
        return "", 404

    del notes[note_id]

    return "", 204


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080, debug=True)
