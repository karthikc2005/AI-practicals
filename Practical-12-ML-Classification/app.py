from flask import Flask, render_template, request
from ml_model import classify

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    prediction = ""
    results = {}

    if request.method == "POST":
        values = [
            float(request.form["a"]),
            float(request.form["b"]),
            float(request.form["c"]),
            float(request.form["d"])
        ]

        choice = request.form["model"]
        prediction, results = classify(values, choice)

    return render_template(
        "index.html",
        prediction=prediction,
        results=results
    )

if __name__ == "__main__":
    app.run(debug=True, port=5012)
    
