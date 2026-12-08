from flask import Flask, request, Response
import hashlib

app = Flask(__name__)

@app.get("/proto")
def proto():
    text = request.args.get("proto")
    
    text = text.replace(".0","")

    return Response(
        text,
        status=200,
        content_type="text/plain; charset=utf-8",
    )

@app.post("/hash")
def sha256_body():
    body = request.get_data(cache=False)
    digest = hashlib.sha256(body).hexdigest()

    return Response(
        digest,
        status=200,
        content_type="text/plain; charset=utf-8",
    )


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=3000)
