from flask import Flask, render_template, request, jsonify
import random
import re

app = Flask(__name__)

@app.route("/")
def landing():
    return render_template("index.html")

@app.route("/checker")
def checker():
    return render_template("checker.html")

@app.route("/generator")
def generator():
    return render_template("generator.html")

@app.route("/check-password", methods=["POST"])
def check_password():
    password = request.json.get("password", "")
    score = 0

    checks = {
        "length": len(password) >= 8,
        "upper": bool(re.search(r"[A-Z]", password)),
        "number": bool(re.search(r"[0-9]", password)),
        "special": bool(re.search(r"[@$!%*?&]", password))
    }

    score = sum(checks.values()) * 25
    return jsonify({"score": score, "checks": checks})

@app.route("/generate-password", methods=["POST"])
def generate_password():
    data = request.json
    base = (
        data.get("character", "") +
        data.get("city", "")
    ).replace(" ", "")

    nums = str(random.randint(10, 99))
    symbol = random.choice("@$!%*?&")
    password = (base + nums + symbol)[:12]

    return jsonify({"password": password})

if __name__ == "__main__":
    app.run(debug=True)
