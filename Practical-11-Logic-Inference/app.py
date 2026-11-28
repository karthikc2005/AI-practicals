from flask import Flask, render_template, request
from logic import inference

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    results = []

    if request.method == "POST":
        p = request.form["p"] == "true"
        q = request.form["q"] == "true"
        results = inference(p, q)

    return render_template("index.html", results=results)

if __name__ == "__main__":
    app.run(debug=True, port=5011)
    
