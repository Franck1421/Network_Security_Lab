from flask import Flask, request, jsonify, session
import ssl

app = Flask("server2")

@app.route("/whoami", methods=["GET"])
def whoami():
    sock: ssl.SSLSocket = request.environ.get("werkzeug.socket")
    cert = sock.getpeercert()
    cn = cert["subject"][0][0][1] 

    print(cn)

    return str(cn), 200   


if __name__ == "__main__":
    context = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
    context.load_cert_chain("cert.pem", "key.pem")
    context.load_verify_locations(cafile="ca.crt")
    context.verify_mode = ssl.CERT_REQUIRED

    app.run(host="0.0.0.0", port=8444, debug=False, ssl_context=context)

