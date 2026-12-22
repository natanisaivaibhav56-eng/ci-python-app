"""A tiny Flask API used to practice CI."""

from flask import Flask, jsonify, request

app = Flask(__name__)


def add(a: float, b: float) -> float:
    """Return the sum of two numbers."""
    return a + b


def is_palindrome(text: str) -> bool:
    """Return True if text reads the same backwards (ignores case and spaces)."""
    cleaned = "".join(ch.lower() for ch in text if ch.isalnum())
    return cleaned == cleaned[::-1]


@app.get("/health")
def health():
    return jsonify(status="ok")


@app.get("/add")
def add_endpoint():
    try:
        a = float(request.args["a"])
        b = float(request.args["b"])
    except (KeyError, ValueError):
        return jsonify(error="query params 'a' and 'b' must be numbers"), 400
    return jsonify(result=add(a, b))


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
