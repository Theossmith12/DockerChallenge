from flask import Flask, request,jsonify


app = Flask(__name__)


@app.route("/name/<name>")
def word(name):
    return jsonify({"Name":name})


@app.route("/health")
def health():
    return jsonify({"stauts","ok"})

if __name__ == "__main__":
    app.run(host="0.0.0.0")

