from flask import Flask, request, jsonify

app = Flask(__name__)
token = ""

@app.route("/", methods=["GET"])
def index():
    return "", 200

@app.route("/claim", methods=["POST"])
def echo():
    global token
    token = request.get_data(as_text=True)
    
    return "", 200

@app.route("/claim", methods=["GET"])
def notes_post():
    global token

    return token, 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080, debug=True)
