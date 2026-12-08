from flask import Flask, request, jsonify, session
import ssl

app = Flask("server1")

app.secret_key = "chiavesegreta"
app.config.update(
    SESSION_COOKIE_SECURE=True,
    SESSION_COOKIE_HTTPONLY=True
)

@app.route("/", methods=["GET"])
def index():
    return "", 200

@app.route("/echo", methods=["GET"])
def echo():
    msg = request.args.get("msg", "")
    
    return jsonify({"msg": msg}), 200

@app.route("/login", methods=["POST"])
def login():
    data = request.get_json()

    if data is None:
        return "", 400

    user = data.get("user")
    pwd = data.get("password")

    if user is None or pwd is None:
        return "", 400

    if pwd == "netsec":
        session["user"] = user
        return "", 200

    return "", 401

@app.route("/me", methods=["GET"])
def me():
    user = session.get("user")

    if user is None:
        return "", 401

    return jsonify({"user": user}), 200   


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8443, debug=False, ssl_context=("cert.pem", "key.pem"))
